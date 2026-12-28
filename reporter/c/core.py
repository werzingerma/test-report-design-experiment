from dataclasses import dataclass


@dataclass(frozen=True)
class Summary:
    status: str
    passed: int
    failed: int
    skipped: int


def summarize(events):
    passed = events.count("P")
    failed = events.count("F")
    skipped = events.count("S")
    status = "FAIL" if failed else "PASS" if passed else "EMPTY"
    return Summary(status, passed, failed, skipped)


def can_release(result):
    return result.status == "PASS" and result.passed + result.failed >= 10


def build(events, render):
    result = summarize(events)
    return render(result), can_release(result)
