def report(events, fmt="text"):
    passed = events.count("P")
    failed = events.count("F")
    status = "FAIL" if failed else "PASS" if passed else "EMPTY"
    release = status == "PASS"
    if fmt == "text":
        return f"{status} p={passed} f={failed}", release
    raise ValueError(fmt)
