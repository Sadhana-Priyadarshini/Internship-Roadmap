SCALE = 100.0


def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def norm_val(val, lo=0.0, hi=SCALE):
    if not is_num(val):
        msg = "Invalid input: val must be numeric."
        print(msg)
        return msg
    if not is_num(lo) or not is_num(hi) or lo > hi:
        msg = "Invalid bounds: check lo and hi."
        print(msg)
        return msg

    if val < lo:
        clamped = float(lo)
    elif val > hi:
        clamped = float(hi)
    else:
        clamped = float(val)

    span = hi - lo
    if span == 0:
        norm = 0.0
    else:
        norm = round((clamped - lo) / span, 4)

    print("Norm:", val, "->", norm)
    return norm


def batch_norm(vals, lo=0.0, hi=SCALE, drop_bad=True):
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
        res = norm_val(v, lo=lo, hi=hi)
        if type(res) is str and res.startswith("Invalid"):
            bad = bad + 1
            if not drop_bad:
                out.append(None)
            continue
        out.append(res)

    print("Batch norm done | ok:", len(out) - bad, "| bad:", bad)
    return {"values": out, "bad": bad}


def make_label(score, cut=50.0):
    if not is_num(score) or not is_num(cut):
        msg = "Invalid input: score and cut must be numeric."
        print(msg)
        return msg
    if score < 0 or score > 100:
        msg = "Invalid input: score must be between 0 and 100."
        print(msg)
        return msg

    if score < cut:
        tag = "low"
    elif score == cut:
        tag = "borderline"
    else:
        tag = "pass"

    print("Label:", score, "cut", cut, "->", tag)
    return tag


# Boundary & invalid checks (lo=0, hi=100, cut=50)
norm_val(-1, 0, 100)
norm_val(0, 0, 100)
norm_val(50, 0, 100)
norm_val(100, 0, 100)
norm_val(105, 0, 100)
norm_val(True, 0, 100)

batch_norm([0, 50, 100, "x", None], lo=0, hi=100, drop_bad=True)
batch_norm([], lo=0, hi=100)

make_label(49.9, 50)
make_label(50, 50)
make_label(50.1, 50)
make_label(101, 50)