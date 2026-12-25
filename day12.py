def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def clean_records(recs, min_score=0.0, max_score=100.0):
    if type(recs) is not list or len(recs) == 0:
        msg = "Invalid input: recs must be a non-empty list."
        print(msg)
        return msg
    if not is_num(min_score) or not is_num(max_score) or min_score > max_score:
        msg = "Invalid bounds: check min_score and max_score."
        print(msg)
        return msg

    kept = []
    dropped = 0

    for r in recs:
        if type(r) is not dict:
            print("Skipping non-dict record:", r)
            dropped = dropped + 1
            continue
        if "id" not in r or "score" not in r:
            print("Skipping record missing id/score:", r)
            dropped = dropped + 1
            continue

        rid = str(r["id"]).strip()
        sc = r["score"]
        if rid == "" or not is_num(sc):
            print("Skipping record with invalid id/score:", r)
            dropped = dropped + 1
            continue
        if sc < min_score or sc > max_score:
            print("Skipping out-of-range record:", rid, sc)
            dropped = dropped + 1
            continue

        kept.append({"id": rid, "score": round(float(sc), 2)})

    print("Cleaned records:", len(kept), "| Dropped:", dropped)
    return {"kept": kept, "dropped": dropped}


def rank_records(recs, top_n=3):
    if type(recs) is not list or len(recs) == 0:
        msg = "Invalid input: recs must be a non-empty list."
        print(msg)
        return msg
    if type(top_n) is bool or type(top_n) is not int or top_n < 1:
        msg = "Invalid input: top_n must be a positive integer."
        print(msg)
        return msg

    ordered = sorted(recs, key=lambda item: (-item["score"], item["id"]))
    top = ordered[:top_n]

    pos = 1
    for item in top:
        print("Rank", pos, ":", item["id"], "->", item["score"])
        pos = pos + 1

    return top


def run_pipeline(raw_recs, cut=50.0, top_n=3):
    cleaned = clean_records(raw_recs, min_score=0.0, max_score=100.0)
    if type(cleaned) is str:
        return cleaned

    kept = cleaned["kept"]
    if len(kept) == 0:
        msg = "Pipeline stopped: no valid records remained."
        print(msg)
        return msg

    if not is_num(cut) or cut < 0 or cut > 100:
        msg = "Invalid input: cut must be between 0 and 100."
        print(msg)
        return msg

    passed = 0
    for item in kept:
        if item["score"] >= cut:
            passed = passed + 1

    top = rank_records(kept, top_n=top_n)
    out = {
        "total_valid": len(kept),
        "dropped": cleaned["dropped"],
        "passed": passed,
        "top": top,
    }
    print("Pipeline output:", out)
    return out


# Boundary & invalid checks (bounds: 0..100, cut: 50)
sample = [
    {"id": "s1", "score": 49.9},
    {"id": "s2", "score": 50.0},
    {"id": "s3", "score": 50.1},
    {"id": "s4", "score": 100.0},
    {"id": "s5", "score": -1},
    {"id": "s6", "score": 105},
    {"id": "s7", "score": True},
    "bad_entry",
]
run_pipeline(sample, cut=50.0, top_n=3)
run_pipeline([], cut=50.0, top_n=2)
run_pipeline([{"id": "s1", "score": 80}], cut=50.0, top_n=0)