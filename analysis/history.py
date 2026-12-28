"""Replay each release directly from its Git tree, without changing the checkout."""

import ast
import csv
import io
import subprocess
import sys
import tempfile
from importlib import import_module
from pathlib import Path
from zipfile import ZipFile

from tests.oracle import check, formats, vectors

REVS = (
    "322362aa8f2e56ce7610e28e3d0193d1675f6b7b",
    "1dec7ceaf7b85b67058b37d68a97cc922888fb2c",
    "a3876d5aef375bce906461f90d2ec4f69b59ae26",
    "9c4bc1939dbfb8239f448b9cbea4a2fbaa9b99be",
    "d03ae64e35cedd12f4d3eeec325c90c6a146151c",
)
OUT = Path("results")


def git(*args):
    return subprocess.check_output(["git", *args])


def table(name, rows):
    OUT.mkdir(exist_ok=True)
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def structure(files):
    functions = {}
    classes = 0
    lines = 0
    for path, body in files.items():
        lines += sum(bool(line.strip()) for line in body.splitlines())
        for node in ast.parse(body).body:
            if isinstance(node, ast.FunctionDef):
                functions[f"{path}:{node.name}"] = ast.dump(node)
            if isinstance(node, ast.ClassDef):
                classes += 1
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        functions[f"{path}:{node.name}.{item.name}"] = ast.dump(item)
    return functions, classes, lines


def verify(files, stage):
    with tempfile.TemporaryDirectory() as tmp:
        package = Path(tmp) / "trial_report"
        package.mkdir()
        for filename, src in files.items():
            (package / filename).write_bytes(src)
        sys.path.insert(0, tmp)
        total = 0
        try:
            report = import_module(package.name).report
            for counts, events in vectors(stage):
                for fmt in formats(stage):
                    check(report, stage, events, counts, fmt)
                    check(report, stage, events[::-1], counts, fmt)
                    total += 1
            try:
                report((), "unknown")
            except ValueError:
                pass
            else:
                raise AssertionError("unknown format accepted")
        finally:
            sys.path.pop(0)
            for mod in list(sys.modules):
                if mod == package.name or mod.startswith(package.name + "."):
                    del sys.modules[mod]
    return total


def run():
    rows = []
    traces = []
    previous = {k: {} for k in "abc"}
    for stage, rev in enumerate(REVS):
        assert git("rev-parse", f"R{stage}").decode().strip() == rev
        if stage:
            assert git("rev-parse", rev + "^").decode().strip() == REVS[stage - 1]
        with ZipFile(io.BytesIO(git("archive", "--format=zip", rev, "reporter"))) as tree:
            for design in "abc":
                prefix = f"reporter/{design}/"
                files = {
                    p.removeprefix(prefix): tree.read(p)
                    for p in tree.namelist()
                    if p.startswith(prefix) and p.endswith(".py")
                }
                checks = verify(files, stage)
                functions, classes, lines = structure(files)
                before = previous[design]
                changed = sorted(
                    k for k in functions.keys() & before.keys() if functions[k] != before[k]
                )
                added = sorted(functions.keys() - before.keys())
                removed = sorted(before.keys() - functions.keys())
                previous[design] = functions
                for event, keys in [
                    ("changed", changed),
                    ("added", added),
                    ("removed", removed),
                ]:
                    for key in keys:
                        traces.append(
                            dict(release=f"R{stage}", design=design, action=event, symbol=key)
                        )
                diff = (
                    git("diff", "--numstat", rev + "^", rev, "--", prefix).decode().splitlines()
                )
                plus = sum(int(line.split("\t")[0]) for line in diff)
                minus = sum(int(line.split("\t")[1]) for line in diff)
                rows.append(
                    dict(
                        release=f"R{stage}",
                        design=design,
                        checks=checks,
                        lines=lines,
                        classes=classes,
                        functions=len(functions),
                        existing_changed=len(changed),
                        new_functions=len(added),
                        removed_functions=len(removed),
                        changed_files=len(diff),
                        added_lines=plus,
                        removed_lines=minus,
                    )
                )
    table("history.csv", rows)
    table("functions.csv", traces)
    print(
        sum(r["checks"] for r in rows), "canonical cases plus the same number in reverse order"
    )
    return rows


if __name__ == "__main__":
    run()
