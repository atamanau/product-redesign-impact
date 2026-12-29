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
    return tables


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=HERE.parent / "data" / "events.parquet")
    parser.add_argument("--charts-dir", type=Path, help="Write the task and weekly comparisons as PNGs")
    args = parser.parse_args()
    tables = analyse(args.data)
    for key, frame in tables.items():
        print(key, frame.to_string(index=False, float_format="{:.3f}".format), sep="\n", end="\n\n")
    if args.charts_dir:
        from charts import render

        render(tables, args.charts_dir)
