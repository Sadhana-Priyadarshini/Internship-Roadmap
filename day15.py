def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def filter_rows(rows, min_s=0.0, tag=None):
    if type(rows) is not list or len(rows) == 0:
        msg = "Invalid input: rows must be a non-empty list."
        print(msg)
        return msg
    if not is_num(min_s) or min_s < 0 or min_s > 100:
        msg = "Invalid input: min_s must be between 0 and 100."
        print(msg)
        return msg
    if tag is not None and (type(tag) is not str or tag.strip() == ""):
        msg = "Invalid input: tag must be None or a non-empty string."
        print(msg)
        return msg

    want = tag.strip().lower() if type(tag) is str else None
    out = []
    skipped = 0

    for r in rows:
        if type(r) is not dict:
            print("Skipping non-dict row:", r)
            skipped = skipped + 1
            continue
        if "id" not in r or "score" not in r or "tag" not in r:
            print("Skipping incomplete row:", r)
            skipped = skipped + 1
            continue

        sc = r["score"]
        if not is_num(sc):
            print("Skipping non-numeric score:", r)
            skipped = skipped + 1
            continue
        if sc < min_s:
            continue

        r_tag = str(r["tag"]).strip().lower()
        if want is not None and r_tag != want:
            continue

        out.append({"id": str(r["id"]).strip(), "score": float(sc), "tag": r_tag})

    print("Filtered rows:", len(out), "| Skipped:", skipped)
    return out


def paginate(rows, page=1, size=2):
    if type(rows) is not list:
        msg = "Invalid input: rows must be a list."
        print(msg)
        return msg
    if type(page) is bool or type(page) is not int or page < 1:
        msg = "Invalid input: page must be a positive integer."
        print(msg)
        return msg
    if type(size) is bool or type(size) is not int or size < 1 or size > 50:
        msg = "Invalid input: size must be between 1 and 50."
        print(msg)
        return msg

    total = len(rows)
    start = (page - 1) * size
    end = start + size
    items = rows[start:end]

    info = {
        "page": page,
        "size": size,
        "total": total,
        "returned": len(items),
        "items": items,
    }
    print("Page", page, "returned", len(items), "of", total)
    return info


def search_by_id(rows, target_id):
    if type(rows) is not list or len(rows) == 0:
        msg = "Invalid input: rows must be a non-empty list."
        print(msg)
        return msg
    if type(target_id) is not str or target_id.strip() == "":
        msg = "Invalid input: target_id must be a non-empty string."
        print(msg)
        return msg

    key = target_id.strip().lower()
    for r in rows:
        if type(r) is dict and str(r.get("id", "")).strip().lower() == key:
            print("Found record:", r)
            return r

    msg = "Record not found: " + target_id
    print(msg)
    return msg


# Boundary & invalid checks (min_s: 0..100, page >= 1, size: 1..50)
sample = [
    {"id": "a1", "score": 49.9, "tag": "nlp"},
    {"id": "a2", "score": 50.0, "tag": "nlp"},
    {"id": "a3", "score": 88.5, "tag": "cv"},
    {"id": "a4", "score": 100.0, "tag": "nlp"},
    {"id": "a5", "score": "bad", "tag": "nlp"},
]

filtered = filter_rows(sample, min_s=50.0, tag="nlp")
if type(filtered) is list:
    paginate(filtered, page=1, size=1)
    paginate(filtered, page=2, size=1)
    paginate(filtered, page=5, size=2)

search_by_id(sample, "A3")
search_by_id(sample, "missing")
filter_rows([], min_s=50.0)
paginate(sample, page=0, size=2)