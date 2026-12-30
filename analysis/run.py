"""Run the redesign notebook against the local Parquet file."""

import argparse
from pathlib import Path

import duckdb
import pandas as pd


HERE = Path(__file__).resolve().parent


def check_events(db):
    invalid = db.execute("""
        WITH ordered AS (
            SELECT *, row_number() OVER w AS seq, lag(event_time) OVER w AS previous_time,
                   lag(event_name) OVER w AS previous_event, lag(task) OVER w AS previous_task
            FROM events WINDOW w AS (PARTITION BY session_id ORDER BY event_no)
        )
        SELECT count(*) FROM ordered
        WHERE seq <> event_no OR previous_time >= event_time
           OR event_name NOT IN ('home_view','navigation','task_view','task_start','task_complete')
           OR (seq=1 AND event_name NOT IN ('home_view','task_view'))
           OR (event_name IN ('task_view','task_start','task_complete')) <> (task IS NOT NULL)
           OR (event_name='task_start' AND (previous_event IS DISTINCT FROM 'task_view'
                                          OR previous_task IS DISTINCT FROM task))
           OR (event_name='task_complete' AND (previous_event IS DISTINCT FROM 'task_start'
                                             OR previous_task IS DISTINCT FROM task))
    """).fetchone()[0]
    if invalid:
        raise ValueError(f"{invalid} out-of-sequence or mismatched events")
    broken = db.execute("""
        SELECT count(*) FROM (
            SELECT session_id FROM events GROUP BY session_id
            HAVING count(DISTINCT region)<>1 OR count(DISTINCT device)<>1
                OR count(DISTINCT homepage)<>1 OR countif(event_name='task_view')>1
        )
    """).fetchone()[0]
    if broken:
        raise ValueError(f"{broken} visits violate the single-task session definition")


def check_results(db, tables):
    expected = db.execute("""
        SELECT count(*) FROM events WHERE event_no=1
          AND event_time::DATE BETWEEN DATE '2025-07-14' AND DATE '2025-11-09'
          AND event_time::DATE NOT BETWEEN DATE '2025-09-08' AND DATE '2025-09-14'
    """).fetchone()[0]
    visits, distinct_ids, wrong_version = db.execute("""
        SELECT count(*), count(DISTINCT session_id),
               countif((region='North' AND period='After') <> (homepage='cards'))
        FROM visits
    """).fetchone()
    if visits != expected or visits != distinct_ids or wrong_version:
        raise ValueError("Release dates, version assignment or visit counts do not reconcile")
    home = tables["overview"].query("entry == 'Homepage'").set_index(["region", "period"])
    weekly = tables["weekly"].groupby(["region", "period"])
    tasks = tables["tasks"].groupby(["region", "period"])
    if len(home) != 4 or not weekly.size().eq(8).all() or len(tables["sensitivity"]) != 16:
        raise ValueError("Expected eight weeks per region and period")
    for actual, measure in [(weekly.visits.sum(), "visits"), (weekly.completions.sum(), "completions"),
                            (tasks.completions.sum(), "completions")]:
        pd.testing.assert_series_equal(actual.sort_index(), home[measure].sort_index(), check_dtype=False)
    # The intervals and moved windows must describe the same estimates as the main comparison.
    main = tables["comparisons"].set_index("comparison").difference_pp
    interval = tables["uncertainty"].set_index("comparison").difference_pp
    windows = tables["windows"].set_index(["comparison", "weeks_each_side"]).difference_pp
    pairs = [(interval["Homepage"], main["Homepage"]), (interval["Homepage, desktop"], main["desktop"]),
             (interval["Homepage, mobile"], main["mobile"]), (interval["Direct"], main["Direct"]),
             (interval["Placebo"], main["Placebo"]), (windows["Release", 8], main["Homepage"]),
             (windows["Placebo", 4], main["Placebo"])]
    if any(abs(a - b) > 1e-9 for a, b in pairs):
        raise ValueError("Uncertainty or window estimates do not match the main comparison")


def contrast(frame, metric):
    values = frame.pivot(index="region", columns="period", values=metric)
    change = values.After - values.Before
    return change.North - change.South


def analyse(path):
    with duckdb.connect(config={"threads": 4, "memory_limit": "2GB"}) as db:
        db.execute("SET TimeZone='UTC'")
        db.execute("SET enable_progress_bar=false")
        db.execute("CREATE TEMP MACRO unix_timestamp(t) AS epoch(t)")
        db.read_parquet(str(path)).create_view("events")
        check_events(db)
        cells = (HERE / "redesign.sql").read_text(encoding="utf-8").split("-- COMMAND ----------")
        db.execute(cells[0])
        db.execute("CREATE TEMP TABLE cached AS SELECT * FROM visits")
        db.execute("CREATE OR REPLACE TEMP VIEW visits AS FROM cached")
        tables = {}
        for cell in cells[1:]:
            key = cell.strip().splitlines()[0].removeprefix("-- result: ")
            tables[key] = db.execute(cell).fetchdf()
        check_results(db, tables)
    tasks = tables["tasks"]
    tasks["views_per_thousand"] = 1000 * tasks.task_views / tasks.homepage_visits
    tables["task_changes"] = pd.DataFrame([
        {"device": device, "task": task, "views_per_1000": contrast(group, "views_per_thousand"),
         "completions_per_1000": contrast(group, "per_thousand")}
        for (device, task), group in tasks.groupby(["device", "task"])
    ])
    # One task per visit: the task-level changes must sum to the device-level change.
    by_device = tables["task_changes"].groupby("device").completions_per_1000.sum() / 10
    overall = tables["comparisons"].set_index("comparison").difference_pp
    pd.testing.assert_series_equal(by_device, overall.loc[by_device.index], check_names=False)
    home = tables["overview"].query("entry == 'Homepage'")
    tables["changes"] = pd.DataFrame([{
        "device_adjusted_pp": contrast(tables["adjusted"], "adjusted_pct"),
        "starts_pp": contrast(home, "start_pct"), "loops_pp": contrast(home, "loop_pct"),
        "mean_clicks": contrast(home, "mean_clicks"), "median_seconds": contrast(home, "median_seconds")
    }])
    # Weekly gap between regions, with the spread that sampling alone would produce.
    weekly = tables["weekly"].pivot(index=["week_start", "period"], columns="region",
                                    values=["visits", "completion_pct"])
    rate, visits = weekly.completion_pct / 100, weekly.visits
    gap = pd.DataFrame({
        "gap_pp": weekly.completion_pct.North - weekly.completion_pct.South,
        "se_pp": 100 * (rate * (1 - rate) / visits).sum(axis=1) ** .5,
    }).reset_index()
    tables["weekly_gap"] = gap
    tables["gap_spread"] = pd.DataFrame([
        {"period": period, "weeks": len(group), "mean_gap_pp": group.gap_pp.mean(),
         "observed_sd_pp": group.gap_pp.std(), "sampling_sd_pp": (group.se_pp ** 2).mean() ** .5}
        for period, group in gap.groupby("period", sort=False)
    ])
    return tables


DERIVED = {
    "task_changes": "Change in the North minus the change in the South, per 1,000 homepage entries on each device. "
                    "Calculated by the runner from `tasks`.",
    "changes": "Change in the North minus the change in the South for the device-adjusted rate and the effort "
               "measures. Calculated by the runner from `adjusted` and `overview`.",
    "weekly_gap": "North minus South completion rate in each week, with the standard error from sampling alone. "
                  "Calculated by the runner from `weekly`.",
    "gap_spread": "How much the weekly gap varied in each period, next to the variation that sampling alone "
                  "would produce. Calculated by the runner from `weekly_gap`.",
}


def markdown(frame):
    def text(column):
        values = frame[column]
        whole = pd.api.types.is_float_dtype(values) and (values.dropna() % 1 == 0).all()
        for value in values:
            if pd.isna(value):
                yield ""
            elif hasattr(value, "strftime"):
                yield value.strftime("%Y-%m-%d")
            elif isinstance(value, float) and not whole:
                yield f"{value:.3f}"
            elif isinstance(value, str):
                yield value
            else:
                yield f"{int(value)}"

    numeric = [pd.api.types.is_numeric_dtype(frame[column]) for column in frame.columns]
    lines = ["| " + " | ".join(frame.columns) + " |",
             "| " + " | ".join("---:" if right else "---" for right in numeric) + " |"]
    lines += ["| " + " | ".join(row) + " |" for row in zip(*(text(column) for column in frame.columns))]
    return "\n".join(lines)


def write_results(tables, path):
    """Pair each query with the rows it returned, like an exported notebook."""
    cells = (HERE / "redesign.sql").read_text(encoding="utf-8").split("-- COMMAND ----------")
    setup = cells[0].split("\n", 1)[1].strip()
    parts = [
        "# Query results",
        "Each query from the [SQL notebook](redesign.sql) with the rows it returned for the default dataset "
        "(seed 92743). The [local runner](run.py) writes this file with `--results`, so it can be regenerated "
        "and compared. The same queries returned the same rows in Databricks SQL. Rates are percentages and "
        "differences are percentage points, to three decimals.",
        "## Setup: one row per visit", f"```sql\n{setup}\n```",
    ]
    for cell in cells[1:]:
        key = cell.strip().splitlines()[0].removeprefix("-- result: ")
        query = cell.strip().split("\n", 1)[1]
        parts += [f"## {key}", f"```sql\n{query}\n```", markdown(tables[key])]
    for key, note in DERIVED.items():
        parts += [f"## {key}", note, markdown(tables[key])]
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=HERE.parent / "data" / "events.parquet")
    parser.add_argument("--charts-dir", type=Path, help="Write the task, weekly and gap comparisons as PNGs")
    parser.add_argument("--results", type=Path, help="Write each query and its rows to a Markdown file")
    args = parser.parse_args()
    tables = analyse(args.data)
    if args.results:
        write_results(tables, args.results)
    for key, frame in tables.items():
        print(key, frame.to_string(index=False, float_format="{:.3f}".format), sep="\n", end="\n\n")
    if args.charts_dir:
        from charts import render

        render(tables, args.charts_dir)
