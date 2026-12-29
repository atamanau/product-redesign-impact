# Reproduce the website events

Run these commands from the repository root in PowerShell with Python 3.12 and [uv](https://docs.astral.sh/uv/). The simulation doesn't require a cloud account or an external dataset.

```powershell
uv venv --python 3.12
uv pip sync requirements.txt --python .\.venv\Scripts\python.exe
& '.\.venv\Scripts\python.exe' '.\generate.py'
```

The [generator](../generate.py) writes `data/events.parquet`. With the default seed (92743) and [pinned packages](../requirements.txt), the file contains 1,107,696 events across 301,151 visits. This includes direct entries and the deployment week. The [measurement rules](measurement.md) explain which visits qualify for the homepage comparison.

The generator won't overwrite an existing file. To create a second copy, use `--output .\data\repeat.parquet`. Use `--seed` to try another sample. Generated files stay outside version control.
