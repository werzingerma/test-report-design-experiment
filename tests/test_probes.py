import pytest

from analysis.probes import FalseGreen, TextOnly, substitute
from tests.oracle import expected, vectors


@pytest.mark.parametrize("design", ["b", "c"])
def test_swapping_renderer(design):
    good = substitute(TextOnly())[design]
    bad = substitute(FalseGreen())[design]
    for counts, events in vectors(4):
        assert good(events) == expected(4, counts, "text")
        text, decision = bad(events)
        assert decision is good(events)[1]
        assert (text != good(events)[0]) == (counts[0] + counts[1] == 0)


@pytest.mark.parametrize("name", "abc")
def test_independent_release_decision(name):
    from importlib import import_module

    report = import_module("reporter." + name).report
    for skips in (0, 1, 3):
        for passed in (9, 10):
            text, decision = report(tuple("P" * passed + "S" * skips))
            assert text.startswith("PASS ")
            assert decision is (passed >= 10)
