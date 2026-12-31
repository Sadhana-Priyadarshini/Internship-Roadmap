def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def clean_series(vals, lo=0.0, hi=100.0):
    if type(vals) is not list or len(vals) == 0:
        msg = "Invalid input: vals must be a non-empty list."
        print(msg)
        return msg
    if not is_num(lo) or not is_num(hi) or lo > hi:
        msg = "Invalid bounds: check lo and hi."
        print(msg)
        return msg

    out = []
    bad = 0
    for v in vals:
        if not is_num(v):
            print("Skipping non-numeric sample:", v)
            bad = bad + 1
            continue
        if v < lo or v > hi:
            print("Skipping out-of-range sample:", v)
            bad = bad + 1
            continue
        out.append(round(float(v), 4))

    print("Clean series:", len(out), "| Skipped:", bad)
    return {"values": out, "bad": bad}


def rolling_avg(vals, win=3):
    if type(vals) is not list or len(vals) == 0:
        msg = "Invalid input: vals must be a non-empty list."
        print(msg)
        return msg
    if type(win) is bool or type(win) is not int or win < 1 or win > len(vals):
        msg = "Invalid input: win must be between 1 and len(vals)."
        print(msg)
        return msg

    avgs = []
    i = 0
    while i <= len(vals) - win:
        chunk = vals[i : i + win]
        avgs.append(round(sum(chunk) / win, 4))
        i = i + 1

    print("Rolling avg (win=" + str(win) + "):", avgs)
    return avgs


def detect_drift(vals, base_win=2, curr_win=2, thresh=10.0):
    if type(vals) is not list or len(vals) < base_win + curr_win:
        msg = "Invalid input: series too short for drift windows."
        print(msg)
        return msg
    if type(base_win) is bool or type(base_win) is not int or base_win < 1:
        msg = "Invalid input: base_win must be a positive integer."
        print(msg)
        return msg
    if type(curr_win) is bool or type(curr_win) is not int or curr_win < 1:
        msg = "Invalid input: curr_win must be a positive integer."
        print(msg)
        return msg
    if not is_num(thresh) or thresh < 0:
        msg = "Invalid input: thresh must be non-negative."
        print(msg)
        return msg

    base_slice = vals[:base_win]
    curr_slice = vals[-curr_win:]
    base_avg = sum(base_slice) / base_win
    curr_avg = sum(curr_slice) / curr_win
    delta = round(curr_avg - base_avg, 4)

    if abs(delta) > thresh:
        status = "drifted"
    elif abs(delta) == thresh:
        status = "at_threshold"
    else:
        status = "stable"

    rep = {
        "base_avg": round(base_avg, 4),
        "curr_avg": round(curr_avg, 4),
        "delta": delta,
        "status": status,
    }
    print("Drift report:", rep)
    return rep


# Boundary & invalid checks (bounds: 0..100, thresh: 10.0)
raw = [0, 50, 52, 55, 88, 92, 100, -1, 105, True, "na"]
cleaned = clean_series(raw, lo=0.0, hi=100.0)

if type(cleaned) is dict and len(cleaned["values"]) > 0:
    vals = cleaned["values"]
    rolling_avg(vals, win=1)
    rolling_avg(vals, win=3)
    rolling_avg(vals, win=len(vals))
    detect_drift(vals, base_win=2, curr_win=2, thresh=10.0)

clean_series([], lo=0.0, hi=100.0)
rolling_avg([10, 20], win=0)
detect_drift([10, 20], base_win=2, curr_win=2, thresh=5.0)