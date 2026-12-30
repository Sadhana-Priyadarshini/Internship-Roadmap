def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def dedup_records(recs, lo=0.0, hi=100.0, policy="max"):
    if type(recs) is not list or len(recs) == 0:
        msg = "Invalid input: recs must be a non-empty list."
        print(msg)
        return msg
    if not is_num(lo) or not is_num(hi) or lo > hi:
        msg = "Invalid bounds: check lo and hi."
        print(msg)
        return msg
    if policy not in ("min", "max", "first", "last"):
        msg = "Invalid input: policy must be min, max, first, or last."
        print(msg)
        return msg

    merged = {}
    skipped = 0
    conflicts = 0

    for r in recs:
        if type(r) is not dict:
            print("Skipping non-dict record:", r)
            skipped = skipped + 1
            continue
        if "id" not in r or "score" not in r:
            print("Skipping incomplete record:", r)
            skipped = skipped + 1
            continue

        rid = str(r["id"]).strip()
        sc = r["score"]
        if rid == "" or not is_num(sc):
            print("Skipping invalid id/score:", r)
            skipped = skipped + 1
            continue
        if sc < lo or sc > hi:
            print("Skipping out-of-range score:", rid, sc)
            skipped = skipped + 1
            continue

        val = round(float(sc), 2)
        if rid not in merged:
            merged[rid] = val
        else:
            conflicts = conflicts + 1
            old = merged[rid]
            if policy == "min":
                merged[rid] = min(old, val)
            elif policy == "max":
                merged[rid] = max(old, val)
            elif policy == "first":
                merged[rid] = old
            else:
                merged[rid] = val

    out = []
    for k in sorted(merged.keys()):
        out.append({"id": k, "score": merged[k]})

    print("Deduped:", len(out), "| Conflicts:", conflicts, "| Skipped:", skipped)
    return {"records": out, "conflicts": conflicts, "skipped": skipped}


def reconcile_batches(left, right, tol=1.0):
    if type(left) is not list or type(right) is not list:
        msg = "Invalid input: left and right must be lists."
        print(msg)
        return msg
    if not is_num(tol) or tol < 0:
        msg = "Invalid input: tol must be a non-negative number."
        print(msg)
        return msg

    l_map = {}
    for r in left:
        if type(r) is dict and "id" in r and "score" in r and is_num(r["score"]):
            l_map[str(r["id"]).strip()] = float(r["score"])

    r_map = {}
    for r in right:
        if type(r) is dict and "id" in r and "score" in r and is_num(r["score"]):
            r_map[str(r["id"]).strip()] = float(r["score"])

    matched = 0
    mismatched = []
    only_left = []
    only_right = []

    for k in sorted(l_map.keys()):
        if k not in r_map:
            only_left.append(k)
        else:
            diff = abs(l_map[k] - r_map[k])
            if diff <= tol:
                matched = matched + 1
            else:
                mismatched.append({"id": k, "diff": round(diff, 2)})

    for k in sorted(r_map.keys()):
        if k not in l_map:
            only_right.append(k)

    report = {
        "matched": matched,
        "mismatched": mismatched,
        "only_left": only_left,
        "only_right": only_right,
    }
    print("Reconcile:", report)
    return report


# Boundary & invalid checks (bounds: 0..100, tol >= 0)
raw = [
    {"id": "u1", "score": 0},
    {"id": "u1", "score": 100},
    {"id": "u2", "score": 72.0},
    {"id": "u2", "score": 72.5},
    {"id": "u3", "score": -1},
    {"id": "u4", "score": 105},
    {"id": "u5", "score": True},
    "bad_row",
]

d_max = dedup_records(raw, lo=0.0, hi=100.0, policy="max")
d_min = dedup_records(raw, lo=0.0, hi=100.0, policy="min")

if type(d_max) is dict and type(d_min) is dict:
    reconcile_batches(d_max["records"], d_min["records"], tol=1.0)
    reconcile_batches(d_max["records"], d_min["records"], tol=0.0)

dedup_records([], policy="max")
reconcile_batches("bad", [])