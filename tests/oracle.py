import json


def formats(stage):
    return ["text"] + (["json"] if stage >= 2 else []) + (["markdown"] if stage >= 4 else [])


def vectors(stage):
    for size in range(13):
        for p in range(size + 1):
            for f in range(size - p + 1):
                s = size - p - f
                if s and not stage:
                    continue
                yield (p, f, s), tuple("P" * p + "F" * f + "S" * s)


def expected(stage, counts, fmt):
    p, f, s = counts
    if p + f == 0:
        status = "EMPTY"
    elif f:
        status = "FAIL"
    else:
        status = "PASS"
    release = f == 0 and p >= (10 if stage >= 3 else 1)
    if fmt == "json":
        return {"passed": p, "failed": f, "skipped": s, "status": status}, release
    title = status if fmt == "text" else f"**{status}**"
    return f"{title} p={p} f={f}" + (f" s={s}" if stage else ""), release


def check(report, stage, events, counts, fmt):
    output, decision = report(events, fmt)
    required, release = expected(stage, counts, fmt)
    assert isinstance(output, str)
    if fmt == "json":
        output = json.loads(output)
        assert all(type(output[key]) is int for key in ("passed", "failed", "skipped"))
    assert output == required
    assert decision is release
