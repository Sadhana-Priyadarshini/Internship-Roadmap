def clip_value(val, lo=0.0, hi=1.0):
    if type(val) is bool or (type(val) is not int and type(val) is not float):
        msg = "Invalid input: val must be numeric."
        print(msg)
        return msg
    if lo > hi:
        msg = "Invalid bounds: lo cannot exceed hi."
        print(msg)
        return msg

    if val < lo:
        out = float(lo)
    elif val > hi:
        out = float(hi)
    else:
        out = float(val)

    print("Clip:", val, "in [", lo, ",", hi, "] ->", out)
    return out


def summarize_metrics(vals, lo=0.0, hi=100.0):
    if type(vals) is not list:
        msg = "Invalid input: vals must be a list."
        print(msg)
        return msg
    if len(vals) == 0:
        msg = "Invalid input: vals cannot be empty."
        print(msg)
        return msg

    clipped = []
    for v in vals:
        if type(v) is bool or (type(v) is not int and type(v) is not float):
            print("Skipping non-numeric value:", v)
            continue
        if v < lo:
            clipped.append(float(lo))
        elif v > hi:
            clipped.append(float(hi))
        else:
            clipped.append(float(v))

    if len(clipped) == 0:
        msg = "No valid numeric values to summarize."
        print(msg)
        return msg

    total = sum(clipped)
    mean = round(total / len(clipped), 2)
    stats = {
        "count": len(clipped),
        "min": min(clipped),
        "max": max(clipped),
        "mean": mean,
    }
    print("Metrics:", stats)
    return stats


# Boundary & invalid checks
clip_value(-0.5, 0.0, 1.0)
clip_value(0.0, 0.0, 1.0)
clip_value(1.5, 0.0, 1.0)
summarize_metrics([0, 50, 100, -5, 120, "bad"])
summarize_metrics([])