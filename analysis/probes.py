"""Deliberately break R4. These examples do not ship in the reporter."""

from dataclasses import replace

from reporter import a, b, c
from reporter.b.core import ReportService
from tests.oracle import expected, vectors

from .history import table


class TextOnly:
    """A complete renderer without any file, network or registration API."""

    def render(self, result):
        return f"{result.status} p={result.passed} f={result.failed} s={result.skipped}"


class FalseGreen(TextOnly):
    """Same method, wrong semantics: assumes zero failures implies success."""

    def render(self, result):
        return super().render(replace(result, status="FAIL" if result.failed else "PASS"))


def substitute(renderer):
    service = ReportService()
    service.register("text", renderer)
    return {"b": service.report, "c": lambda events: c.build(events, renderer.render)}


def probe():
    rows = []
    for renderer in (TextOnly(), FalseGreen()):
        for design, report in substitute(renderer).items():
            for counts, events in vectors(4):
                want, release = expected(4, counts, "text")
                text, actual = report(events)
                assert actual is release
                rows.append(
                    dict(
                        probe=type(renderer).__name__,
                        design=design,
                        events="".join(events),
                        expected=want,
                        actual=text,
                        correct=text == want,
                    )
                )
    table("substitution.csv", rows)
    cases = []
    for design, package in [("a", a), ("b", b), ("c", c)]:
        for counts, events in vectors(4):
            text, release = package.report(events)
            assert (text, release) == expected(4, counts, "text")
            status = text.split()[0]
            # Two faulty clients collapse two decisions into one.
            from_status = status == "PASS"
            from_release = "EMPTY" if status == "EMPTY" else "PASS" if release else "FAIL"
            if from_status != release or from_release != status:
                cases.append(
                    dict(
                        design=design,
                        events="".join(events),
                        status=status,
                        release=release,
                        faulty_release=from_status,
                        faulty_status=from_release,
                    )
                )
    table("merged_rules.csv", cases)
    for name in ("TextOnly", "FalseGreen"):
        selected = [r for r in rows if r["probe"] == name]
        print(name, sum(not r["correct"] for r in selected), "mismatches in", len(selected))
    print("Merged decisions:", len(cases), "mismatches over three implementations")
    return rows, cases


if __name__ == "__main__":
    probe()
