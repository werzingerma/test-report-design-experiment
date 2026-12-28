# Test reports · SOLID, DRY, KISS and YAGNI

[![Replay CI report designs](https://github.com/werzingerma/test-report-design-experiment/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/werzingerma/test-report-design-experiment/actions/workflows/tests.yml)
[German article](https://werzingerma.github.io/#/software-architecture/1/4) · [Field report](https://werzingerma.github.io/#/software-architecture/1/4/testbericht) · [Study plan](docs/protocol.md) · [Results and limits](docs/results.md) · [Reproduce](docs/reproduction.md)

**Nine passes, one skip. The report is green. Should this build ship?**

A toy CI service takes one event per test and returns a report plus a release decision. Three designs evolve through the same five requests. A single function is enough to start. When is it worth adding a place to plug in a renderer?

```sh
git clone https://github.com/werzingerma/test-report-design-experiment.git
cd test-report-design-experiment
uv sync --locked
uv run python -m reporter c PPPPPPPPPS text
uv run python -m reporter b PPPPPPPPPP json
uv run python -m reporter a SSS markdown
```

`P` means passed, `F` failed and `S` skipped. The first example prints `PASS p=9 f=0 s=1` and `release: False`. The ten-test rule is an invented requirement for this study.

## Three designs

- [A · Direct](reporter/a) keeps one function and a branch for each format.
- [B · Early extension](reporter/b) defines a renderer protocol and registry in the first release.
- [C · Incremental](reporter/c) starts like A and extracts a callable when JSON arrives.

## Five releases, one history

Numbers are nonblank Python lines inside each design. Click a version for the actual diff.

| Release | A | B | C |
|---|---:|---:|---:|
| [R0 · Text](https://github.com/werzingerma/test-report-design-experiment/tree/R0) | 8 | 37 | 8 |
| [R1 · Count skips](https://github.com/werzingerma/test-report-design-experiment/compare/R0...R1) | 9 | 39 | 9 |
| [R2 · JSON](https://github.com/werzingerma/test-report-design-experiment/compare/R1...R2) | 14 | 47 | 33 |
| [R3 · Release threshold](https://github.com/werzingerma/test-report-design-experiment/compare/R2...R3) | 14 | 47 | 33 |
| [R4 · Markdown](https://github.com/werzingerma/test-report-design-experiment/compare/R3...R4) | 16 | 53 | 36 |

![Nonblank production lines across the five releases](results/size.png)

B adds JSON without changing an existing function. C achieves the same property for Markdown. A needs just two new lines in its existing function to support Markdown. The metrics answer different questions.

## Replay

```sh
uv run --locked pytest -q
uv run --locked python -m analysis.history
uv run --locked python -m analysis.probes
uv run --locked python -m analysis.charts
```

[Release metrics](results/history.csv) · [Changed functions](results/functions.csv) · [Renderer substitutions](results/substitution.csv) · [Cases where status and release differ](results/merged_rules.csv)

The replay checks 11,193 release/design/format/input combinations and repeats them in reversed event order. The faulty variants live only in the [probes](analysis/probes.py).
