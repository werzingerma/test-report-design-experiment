# Reproduce the results

Use a full Git clone with version tags, Python 3.13 and uv. A source ZIP does not contain the historical objects. Work from the repository root on main.

```sh
uv sync --locked
uv run --locked ruff check
uv run --locked ruff format --check
uv run --locked pytest -q
uv run --locked python -m analysis.history
uv run --locked python -m analysis.probes
uv run --locked python -m analysis.charts
git diff --exit-code -- 'results/*.csv'
```

[History](../analysis/history.py) checks the pinned tag IDs and parent links before running trusted Python from each design in a fresh temporary package. It does not switch your checkout. The shared [oracle](../tests/oracle.py) defines expected outputs separately. It tests every count triple up to twelve total events (only P and F for R0), canonical and reversed order. JSON is compared by parsed values. Text and Markdown require exact strings. Reversing can yield the same input again. Unknown-format checks are extra.

Lines exclude blanks inside reporter/a, b or c. Git additions and removals include blanks. Definitions include methods and protocol declarations. The syntax comparison uses file path, qualified symbol name and the full function AST without source positions. A moved function can appear as a deletion plus an addition. Imports, registry entries and class fields can change without altering a function. These measures intentionally answer different questions.

```sh
git diff R1 R2 -- reporter/c
git diff R3 R4 -- reporter/a
uv run python -m reporter c PPPPPPPPPS text
uv run python -m reporter c PPPPPPPPPP text
```

The [probes](../analysis/probes.py) use the current R4 reporter and write CSV files separately from the historical run. Charts read those measurements. Font rendering may vary. Each CSV is regenerated in CI.
