import json


def report(events, fmt="text"):
    passed = events.count("P")
    failed = events.count("F")
    skipped = events.count("S")
    status = "FAIL" if failed else "PASS" if passed else "EMPTY"
    release = status == "PASS" and passed + failed >= 10
    if fmt == "text":
        return f"{status} p={passed} f={failed} s={skipped}", release
    if fmt == "json":
        return json.dumps(
            dict(status=status, passed=passed, failed=failed, skipped=skipped)
        ), release
    if fmt == "markdown":
        return f"**{status}** p={passed} f={failed} s={skipped}", release
    raise ValueError(fmt)
