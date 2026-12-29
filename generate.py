"""Generate fictional portal events. No customer or production data is required."""

import argparse
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq


START = int(datetime(2025, 7, 14, tzinfo=timezone.utc).timestamp())
TASKS = ("policy_document", "claim_evidence", "annual_mileage", "payment_date")
SCHEMA = pa.schema([
    ("session_id", pa.int64()), ("event_no", pa.int8()), ("event_time", pa.timestamp("us", tz="UTC")),
    ("region", pa.string()), ("device", pa.string()), ("homepage", pa.string()),
    ("event_name", pa.string()), ("task", pa.string()),
])


def visit(rng, session, week, region, task, mobile, cards, day, shared):
    timestamp = START + (7 * week + day) * 86400 + int(rng.triangular(0, 17, 24) * 3600)
    context = (region, "mobile" if mobile else "desktop", "cards" if cards else "list")
    events = []

    def record(name, seconds=0, target=None):
        nonlocal timestamp
        timestamp += seconds
        events.append((session, len(events) + 1, timestamp * 1_000_000, *context, name, target))

    def navigate():
        record("navigation", int(rng.integers(2, 12)) + 2 * mobile)

    if rng.random() >= .18:
        record("home_view")
        # Some customers only need information visible on the homepage.
        if rng.random() < .19 + .03 * mobile:
            return events
        navigate()
        if not cards and rng.random() < .48:
            navigate()
        detour = (.13 + .04 * mobile) if not cards else (.05, .12, .19, .14)[task] + .06 * mobile
        if rng.random() < detour:
            navigate()
            record("home_view", 1)
            if rng.random() < .27:
                return events
            navigate()

        reach = (.78, .87, .81, .84)[task] - .04 * mobile
        if cards:
            reach += (.12, -.19 if mobile else -.03, -.10 if mobile else .02, .03)[task]
        if rng.random() >= reach:
            return events
        record("task_view", int(rng.integers(1, 5)), TASKS[task])
    else:
        record("task_view", target=TASKS[task])

    if rng.random() < (.91, .84, .78, .86)[task] - .04 * mobile + shared:
        record("task_start", int(rng.integers(3, 27)) + 3 * mobile, TASKS[task])
        if rng.random() < (.97, .73, .85, .82)[task] - .05 * mobile:
            record("task_complete", int(rng.integers(2, (12, 240, 90, 75)[task])), TASKS[task])
    return events


def generate(output, seed):
    rng = np.random.default_rng(seed)
    output.parent.mkdir(parents=True, exist_ok=True)
    session = 0
    with pq.ParquetWriter(output, SCHEMA, compression="zstd") as writer:
        for week in range(17):
            shared = rng.normal(0, .009) - (.018 if week >= 9 else 0)
            for region in ("North", "South"):
                n = int(rng.poisson(9400 if region == "North" else 8300))
                mobile_share = (.64 if region == "North" else .57) + (.045 if week >= 9 else 0)
                tasks = rng.choice(len(TASKS), n, p=[.39, .26, .15, .20])
                rows = []
                for task in tasks:
                    session += 1
                    day = int(rng.integers(7))
                    cards = region == "North" and (week > 8 or (week == 8 and day >= 3))
                    rows.extend(visit(rng, session, week, region, task, rng.random() < mobile_share,
                                      cards, day, shared))
                writer.write_table(pa.Table.from_arrays(
                    [pa.array(values, type=field.type) for field, values in zip(SCHEMA, zip(*rows), strict=True)],
                    schema=SCHEMA))
    print(f"Generated {session:,} visits in {output.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=92743)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "data" / "events.parquet")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("File already exists. Pass --output with a new path to keep the original.")
    generate(args.output, args.seed)
