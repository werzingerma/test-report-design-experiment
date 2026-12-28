from importlib import import_module
from pathlib import Path

import pytest

from tests.oracle import check, formats, vectors

STAGE = int(Path(__file__).with_name("release.txt").read_text())


@pytest.mark.parametrize("name", "abc")
@pytest.mark.parametrize("fmt", formats(STAGE))
def test_contract(name, fmt):
    report = import_module("reporter." + name).report
    for counts, events in vectors(STAGE):
        check(report, STAGE, events, counts, fmt)
        check(report, STAGE, events[::-1], counts, fmt)


@pytest.mark.parametrize("name", "abc")
def test_public_api(name):
    report = import_module("reporter." + name).report
    assert report(()) == report((), "text")
    with pytest.raises(ValueError):
        report((), "unknown")
