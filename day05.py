def count_words(words):
    if type(words) is not list:
        msg = "Invalid input: words must be a list."
        print(msg)
        return msg
    if len(words) == 0:
        msg = "Invalid input: words list cannot be empty."
        print(msg)
        return msg

    freq = {}
    seen = set()
    skipped = 0

    for w in words:
        if type(w) is not str:
            print("Skipping non-string item:", w)
            skipped = skipped + 1
            continue
        clean = w.strip().lower()
        if clean == "":
            print("Skipping blank word.")
            skipped = skipped + 1
            continue

        seen.add(clean)
        if clean in freq:
            freq[clean] = freq[clean] + 1
        else:
            freq[clean] = 1

    if len(freq) == 0:
        msg = "No valid words found."
        print(msg)
        return msg

    print("Unique words:", len(seen), "| Skipped:", skipped)
    for k in freq:
        print("Word:", k, "-> Count:", freq[k])
    return freq


def merge_scores(base, extra):
    if type(base) is not dict or type(extra) is not dict:
        msg = "Invalid input: both base and extra must be dicts."
        print(msg)
        return msg

    out = {}
    for k in base:
        v = base[k]
        if type(v) is bool or (type(v) is not int and type(v) is not float):
            print("Skipping invalid base score for:", k)
            continue
        if v < 0 or v > 100:
            print("Skipping out-of-range base score for:", k)
            continue
        out[k] = v

    for k in extra:
        v = extra[k]
        if type(v) is bool or (type(v) is not int and type(v) is not float):
            print("Skipping invalid extra score for:", k)
            continue
        if v < 0 or v > 100:
            print("Skipping out-of-range extra score for:", k)
            continue
        if k in out and out[k] > v:
            out[k] = out[k]
        else:
            out[k] = v

    print("Merged scores:", out)
    return out


# Boundary & invalid checks
count_words(["AI", "ai", "ML", "", "   ", 42])
count_words([])
merge_scores({"a": 80, "b": 105}, {"b": 90, "c": -1, "d": True})
merge_scores("bad", {})