# Reproduce the website events

Run these commands from the repository root with Python 3.12 and [uv](https://docs.astral.sh/uv/). The simulation doesn't require a cloud account or an external dataset.

```powershell
uv venv --python 3.12
uv pip sync requirements.txt --python .\.venv\Scripts\python.exe
& '.\.venv\Scripts\python.exe' '.\generate.py'
```

The commands on this page are written for PowerShell on Windows, which is where I ran them. On macOS or Linux only the interpreter path changes:

```bash
uv venv --python 3.12
uv pip sync requirements.txt --python .venv/bin/python
.venv/bin/python generate.py
```

The [generator](../generate.py) writes `data/events.parquet`. With the default seed (92743) and [pinned packages](../requirements.txt), the file contains 1,107,696 events across 301,151 visits. This includes direct entries and the deployment week. The [measurement rules](measurement.md) explain which visits qualify for the homepage comparison.

The generator won't overwrite an existing file. To create a second copy, use `--output .\data\repeat.parquet`. Use `--seed` to try another sample. Generated files stay outside version control.

## Run the investigation

```powershell
& '.\.venv\Scripts\python.exe' '.\analysis\run.py'
```

The [local runner](../analysis/run.py) reads `data/events.parquet` by default. Pass `--data .\data\repeat.parquet` to use another sample. It checks event order, task identifiers and rollout dates, then reconciles weekly counts and individual task completions with the regional and device totals.

The [SQL notebook](../analysis/redesign.sql) produces eight tables: an overview, weekly completion, regional comparisons, rates at a common device mix, task funnels, a sensitivity check that excludes one week at a time, sampling ranges for the main comparisons and the same comparison at other dates and window lengths. The runner also calculates task and effort differences and the weekly gap between regions from those tables. Positive differences mean a larger increase or a smaller decline in the North. For time and clicks, a negative difference means less effort among visitors who started a task.

```powershell
& '.\.venv\Scripts\python.exe' -m unittest discover -s analysis
```

The [test](../analysis/test_redesign.py) applies the visit definition to a few hand-made sessions: clicks without a confirmed task aren't a success, and a visit during the deployment week is excluded.

## Check the published results

```powershell
& '.\.venv\Scripts\python.exe' '.\analysis\run.py' --results '.\data\results.md'
```

This writes each query and the rows it returned to a Markdown file. With the default dataset, the output is identical to the [published results](../analysis/results.md).

## Recreate the figures

```powershell
& '.\.venv\Scripts\python.exe' '.\analysis\run.py' --charts-dir '.\data\figures'
```

The [chart script](../analysis/charts.py) uses the same query results. It writes `tasks.png`, `weekly.png` and `gap.png` to the chosen directory. The command above keeps the new copies separate from the figures in the report.

## Run the same SQL in Databricks

Load the generated Parquet file as a table named `events` in a separate schema. Import the SQL source as a notebook, select that schema and set the session time zone to UTC with `SET TIME ZONE 'UTC'`. Run the cells in order in one session. The first cell creates a temporary `visits` view. The date of the first event determines the reporting week, even for visits that cross midnight.

For the default dataset, all 119 rows across the eight SQL result sets matched the local DuckDB run. The local runner supplies a DuckDB equivalent of `unix_timestamp` and materialises `visits` once. It doesn't need a Databricks account.
