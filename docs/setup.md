# Reproduce the website events

Run these commands from the repository root in PowerShell with Python 3.12 and [uv](https://docs.astral.sh/uv/). The simulation doesn't require a cloud account or an external dataset.

```powershell
uv venv --python 3.12
uv pip sync requirements.txt --python .\.venv\Scripts\python.exe
& '.\.venv\Scripts\python.exe' '.\generate.py'
```

The [generator](../generate.py) writes `data/events.parquet`. With the default seed (92743) and [pinned packages](../requirements.txt), the file contains 1,107,696 events across 301,151 visits. This includes direct entries and the deployment week. The [measurement rules](measurement.md) explain which visits qualify for the homepage comparison.

The generator won't overwrite an existing file. To create a second copy, use `--output .\data\repeat.parquet`. Use `--seed` to try another sample. Generated files stay outside version control.

## Run the investigation

```powershell
& '.\.venv\Scripts\python.exe' '.\analysis\run.py'
```

The [local runner](../analysis/run.py) reads `data/events.parquet` by default. Pass `--data .\data\repeat.parquet` to use another sample. It checks event order, task identifiers and rollout dates, then reconciles weekly counts and individual task completions with the regional and device totals.

The [SQL notebook](../analysis/redesign.sql) produces six tables: an overview, weekly completion, regional comparisons, rates at a common device mix, task funnels and a sensitivity check that excludes one week at a time. The runner also calculates task and effort differences from those tables. Positive differences mean a larger increase or a smaller decline in the North. For time and clicks, a negative difference means less effort among visitors who started a task.

## Recreate the figures

```powershell
& '.\.venv\Scripts\python.exe' '.\analysis\run.py' --charts-dir '.\data\figures'
```

The [chart script](../analysis/charts.py) uses the same query results. It writes `tasks.png` and `weekly.png` to the chosen directory. The command above keeps the new copies separate from the figures in the report.

## Run the same SQL in Databricks

Load the generated Parquet file as a table named `events` in a separate schema. Import the SQL source as a notebook, select that schema and set the session time zone to UTC with `SET TIME ZONE 'UTC'`. Run the cells in order in one session. The first cell creates a temporary `visits` view. The date of the first event determines the reporting week, even for visits that cross midnight.

For the default dataset, all 97 rows across the six SQL result sets matched the local DuckDB run. The local runner supplies a DuckDB equivalent of `unix_timestamp` and materialises `visits` once. It doesn't need a Databricks account.
