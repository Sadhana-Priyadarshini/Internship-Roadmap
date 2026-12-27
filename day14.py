def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def clamp_score(val, lo=0.0, hi=100.0):
    if not is_num(val):
        msg = "Invalid input: score must be numeric."
        print(msg)
        return msg
    if not is_num(lo) or not is_num(hi) or lo > hi:
        msg = "Invalid bounds: check lo and hi."
        print(msg)
        return msg

    if val < lo:
        out = float(lo)
    elif val > hi:
        out = float(hi)
    else:
        out = float(val)

    return round(out, 2)


def make_tracker(name, cut=50.0):
    if type(name) is not str or name.strip() == "":
        msg = "Invalid input: name must be a non-empty string."
        print(msg)
        return msg
    if not is_num(cut) or cut < 0 or cut > 100:
        msg = "Invalid input: cut must be between 0 and 100."
        print(msg)
        return msg

    return {
        "name": name.strip(),
        "cut": float(cut),
        "scores": [],
        "pass": 0,
        "fail": 0,
    }


def add_score(trk, val):
    if type(trk) is not dict or "scores" not in trk:
        msg = "Invalid input: trk must be a tracker dict."
        print(msg)
        return msg

    sc = clamp_score(val, 0.0, 100.0)
    if type(sc) is str:
        return sc

    trk["scores"].append(sc)
    if sc >= trk["cut"]:
        trk["pass"] = trk["pass"] + 1
        tag = "pass"
    else:
        trk["fail"] = trk["fail"] + 1
        tag = "fail"

    print("Tracker", trk["name"], "added", sc, "->", tag)
    return tag


def diff_trackers(prev, curr):
    if type(prev) is not dict or type(curr) is not dict:
        msg = "Invalid input: prev and curr must be tracker dicts."
        print(msg)
        return msg
    if "scores" not in prev or "scores" not in curr:
        msg = "Invalid input: missing scores in tracker."
        print(msg)
        return msg

    n_prev = len(prev["scores"])
    n_curr = len(curr["scores"])
    avg_prev = round(sum(prev["scores"]) / n_prev, 2) if n_prev > 0 else 0.0
    avg_curr = round(sum(curr["scores"]) / n_curr, 2) if n_curr > 0 else 0.0

    delta = {
        "added_items": n_curr - n_prev,
        "avg_delta": round(avg_curr - avg_prev, 2),
        "pass_delta": curr.get("pass", 0) - prev.get("pass", 0),
        "fail_delta": curr.get("fail", 0) - prev.get("fail", 0),
    }
    print("Diff summary:", delta)
    return delta


# Boundary & invalid checks (cut = 50, range = 0..100)
t1 = make_tracker("batch_a", cut=50.0)
if type(t1) is dict:
    add_score(t1, -5)
    add_score(t1, 0)
    add_score(t1, 50)
    add_score(t1, 100)
    add_score(t1, 105)
    add_score(t1, True)

t2 = make_tracker("batch_a", cut=50.0)
if type(t2) is dict:
    for s in [-5, 0, 50, 100, 105, 75, 90]:
        add_score(t2, s)

diff_trackers(t1, t2)
make_tracker("", cut=50.0)
diff_trackers("bad", {})