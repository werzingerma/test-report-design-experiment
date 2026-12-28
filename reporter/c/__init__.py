import json
from dataclasses import asdict

from .core import build


def as_text(result):
    return f"{result.status} p={result.passed} f={result.failed} s={result.skipped}"


def as_json(result):
    return json.dumps(asdict(result))


FORMATS = {
    "text": as_text,
    "json": as_json,
}


def report(events, fmt="text"):
    if fmt not in FORMATS:
        raise ValueError(fmt)
    return build(events, FORMATS[fmt])
