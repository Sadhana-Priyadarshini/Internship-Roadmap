def safe_divide(num, den):
    if type(num) is bool or (type(num) is not int and type(num) is not float):
        msg = "Invalid input: num must be numeric."
        print(msg)
        return msg
    if type(den) is bool or (type(den) is not int and type(den) is not float):
        msg = "Invalid input: den must be numeric."
        print(msg)
        return msg
    if den == 0:
        msg = "Invalid input: den cannot be zero."
        print(msg)
        return msg

    res = round(num / den, 4)
    print("Divide:", num, "/", den, "->", res)
    return res


def parse_scores(raw_vals, lo=0.0, hi=100.0):
    if type(raw_vals) is not list:
        msg = "Invalid input: raw_vals must be a list."
        print(msg)
        return msg
    if len(raw_vals) == 0:
        msg = "Invalid input: raw_vals cannot be empty."
        print(msg)
        return msg
    if lo > hi:
        msg = "Invalid bounds: lo cannot exceed hi."
        print(msg)
        return msg

    ok = []
    bad = 0

    for item in raw_vals:
        if type(item) is bool:
            print("Skipping bool item:", item)
            bad = bad + 1
            continue
        if type(item) is int or type(item) is float:
            val = float(item)
        elif type(item) is str:
            txt = item.strip()
            try:
                val = float(txt)
            except ValueError:
                print("Skipping non-numeric text:", item)
                bad = bad + 1
                continue
        else:
            print("Skipping unsupported item:", item)
            bad = bad + 1
            continue

        if val < lo or val > hi:
            print("Skipping out-of-range score:", val)
            bad = bad + 1
            continue

        ok.append(round(val, 2))

    if len(ok) == 0:
        msg = "No valid scores parsed."
        print(msg)
        return msg

    summary = {
        "count": len(ok),
        "bad": bad,
        "min": min(ok),
        "max": max(ok),
        "avg": round(sum(ok) / len(ok), 2),
        "values": ok,
    }
    print("Parsed summary:", summary)
    return summary


def run_batch(pairs):
    if type(pairs) is not list or len(pairs) == 0:
        msg = "Invalid input: pairs must be a non-empty list."
        print(msg)
        return msg

    done = 0
    errs = 0

    for p in pairs:
        if type(p) is not tuple and type(p) is not list:
            print("Skipping invalid pair:", p)
            errs = errs + 1
            continue
        if len(p) != 2:
            print("Skipping pair with wrong length:", p)
            errs = errs + 1
            continue

        out = safe_divide(p[0], p[1])
        if type(out) is str and out.startswith("Invalid"):
            errs = errs + 1
        else:
            done = done + 1

    print("Batch done:", done, "| Errors:", errs)
    return {"done": done, "errors": errs}


# Boundary & invalid checks
safe_divide(10, 2)
safe_divide(10, 0)
safe_divide(True, 2)

parse_scores(["0", "50.5", "100", "-1", "105", "abc", True])
parse_scores([])

run_batch([(10, 4), (9, 3), (5, 0), ("bad", 2), (1,)])