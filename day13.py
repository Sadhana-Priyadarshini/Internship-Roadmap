import json


def is_num(val):
    if type(val) is bool:
        return False
    if type(val) is int or type(val) is float:
        return True
    return False


def merge_cfg(base, over):
    if type(base) is not dict or type(over) is not dict:
        msg = "Invalid input: base and over must be dicts."
        print(msg)
        return msg

    cfg = {}
    for k in base:
        cfg[k] = base[k]

    for k in over:
        v = over[k]
        if k in cfg and type(cfg[k]) is dict and type(v) is dict:
            cfg[k] = merge_cfg(cfg[k], v)
        else:
            cfg[k] = v

    print("Merged cfg keys:", list(cfg.keys()))
    return cfg


def audit_rec(rec, min_s=0.0, max_s=100.0):
    if type(rec) is not dict:
        msg = "Invalid input: rec must be a dict."
        print(msg)
        return msg
    if min_s > max_s:
        msg = "Invalid bounds: min_s cannot exceed max_s."
        print(msg)
        return msg

    errs = []
    req = ["id", "score", "active"]
    for k in req:
        if k not in rec:
            errs.append("missing:" + k)

    if "id" in rec and (type(rec["id"]) is not str or rec["id"].strip() == ""):
        errs.append("bad:id")

    if "score" in rec:
        sc = rec["score"]
        if not is_num(sc):
            errs.append("type:score")
        elif sc < min_s or sc > max_s:
            errs.append("range:score")

    if "active" in rec and type(rec["active"]) is not bool:
        errs.append("type:active")

    ok = len(errs) == 0
    print("Audit", rec.get("id", "?"), "-> ok:", ok, "| errs:", errs)
    return {"ok": ok, "errs": errs}


def audit_batch(recs, min_s=0.0, max_s=100.0):
    if type(recs) is not list or len(recs) == 0:
        msg = "Invalid input: recs must be a non-empty list."
        print(msg)
        return msg

    ok_cnt = 0
    bad_cnt = 0
    for r in recs:
        res = audit_rec(r, min_s=min_s, max_s=max_s)
        if type(res) is dict and res["ok"]:
            ok_cnt = ok_cnt + 1
        else:
            bad_cnt = bad_cnt + 1

    print("Batch audit -> ok:", ok_cnt, "| bad:", bad_cnt)
    return {"ok": ok_cnt, "bad": bad_cnt}


def dump_audit(path, data):
    if type(path) is not str or path.strip() == "":
        msg = "Invalid input: path must be a non-empty string."
        print(msg)
        return msg
    if type(data) is not dict:
        msg = "Invalid input: data must be a dict."
        print(msg)
        return msg

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print("Saved audit JSON:", path)
    return True


# Boundary & invalid checks (bounds: 0..100)
base_cfg = {"cut": 50, "meta": {"retries": 1, "strict": False}}
over_cfg = {"meta": {"retries": 3}}
cfg = merge_cfg(base_cfg, over_cfg)

batch = [
    {"id": "r1", "score": 0, "active": True},
    {"id": "r2", "score": 50, "active": False},
    {"id": "r3", "score": 100, "active": True},
    {"id": "r4", "score": -1, "active": True},
    {"id": "r5", "score": 101, "active": True},
    {"id": "r6", "score": "80", "active": "yes"},
    {"id": "", "score": 70, "active": True},
    "bad_row",
]
summary = audit_batch(batch, min_s=0.0, max_s=100.0)
if type(summary) is dict:
    dump_audit("day13_audit.json", {"cfg": cfg, "summary": summary})
audit_batch([])