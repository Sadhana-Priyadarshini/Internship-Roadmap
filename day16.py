def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def group_scores(rows, lo=0.0, hi=100.0):
    if type(rows) is not list or len(rows) == 0:
        msg = "Invalid input: rows must be a non-empty list."
        print(msg)
        return msg
    if not is_num(lo) or not is_num(hi) or lo > hi:
        msg = "Invalid bounds: check lo and hi."
        print(msg)
        return msg

    groups = {}
    bad = 0

    for r in rows:
        if type(r) is not dict:
            print("Skipping non-dict row:", r)
            bad = bad + 1
            continue
        if "grp" not in r or "val" not in r:
            print("Skipping incomplete row:", r)
            bad = bad + 1
            continue

        g = str(r["grp"]).strip().lower()
        v = r["val"]
        if g == "" or not is_num(v):
            print("Skipping invalid grp/val:", r)
            bad = bad + 1
            continue
        if v < lo or v > hi:
            print("Skipping out-of-range value:", g, v)
            bad = bad + 1
            continue

        if g not in groups:
            groups[g] = []
        groups[g].append(float(v))

    print("Grouped keys:", len(groups), "| Bad rows:", bad)
    return {"groups": groups, "bad": bad}


def summarize_groups(groups):
    if type(groups) is not dict or len(groups) == 0:
        msg = "Invalid input: groups must be a non-empty dict."
        print(msg)
        return msg

    summary = {}
    for g in sorted(groups.keys()):
        vals = groups[g]
        if type(vals) is not list or len(vals) == 0:
            print("Skipping empty group:", g)
            continue

        n = len(vals)
        mn = min(vals)
        mx = max(vals)
        avg = round(sum(vals) / n, 2)
        summary[g] = {"count": n, "min": mn, "max": mx, "avg": avg}
        print("Group", g, "->", summary[g])

    return summary


def top_group(summary, min_cnt=1):
    if type(summary) is not dict or len(summary) == 0:
        msg = "Invalid input: summary must be a non-empty dict."
        print(msg)
        return msg
    if type(min_cnt) is bool or type(min_cnt) is not int or min_cnt < 1:
        msg = "Invalid input: min_cnt must be a positive integer."
        print(msg)
        return msg

    best_g = None
    best_avg = -1.0

    for g in summary:
        st = summary[g]
        if st["count"] < min_cnt:
            continue
        if st["avg"] > best_avg or (st["avg"] == best_avg and (best_g is None or g < best_g)):
            best_avg = st["avg"]
            best_g = g

    if best_g is None:
        msg = "No group met min_cnt requirement."
        print(msg)
        return msg

    print("Top group:", best_g, "| avg:", best_avg)
    return {"group": best_g, "avg": best_avg}


# Boundary & invalid checks (bounds: 0..100, min_cnt >= 1)
rows = [
    {"grp": "nlp", "val": 0},
    {"grp": "nlp", "val": 50},
    {"grp": "nlp", "val": 100},
    {"grp": "cv", "val": 85.5},
    {"grp": "cv", "val": 92.0},
    {"grp": "cv", "val": -2},
    {"grp": "audio", "val": 105},
    {"grp": "audio", "val": "bad"},
    "bad_entry",
]

res = group_scores(rows, lo=0.0, hi=100.0)
if type(res) is dict and len(res["groups"]) > 0:
    rep = summarize_groups(res["groups"])
    if type(rep) is dict:
        top_group(rep, min_cnt=2)
        top_group(rep, min_cnt=5)

group_scores([], lo=0.0, hi=100.0)
summarize_groups({})