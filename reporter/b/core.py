from dataclasses import dataclass
from typing import Protocol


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


class Renderer(Protocol):
    def render(self, result: Summary) -> str: ...


class ReportService:
    def __init__(self):
        self._formats: dict[str, Renderer] = {}

    def register(self, name: str, renderer: Renderer):
        if name in self._formats:
            raise ValueError(name)
        self._formats[name] = renderer

    def report(self, events, fmt="text"):
        if fmt not in self._formats:
            raise ValueError(fmt)
        result = summarize(events)
        return self._formats[fmt].render(result), can_release(result)
