import csv
import os


def read_rows(path, min_cols=2, max_cols=4):
    if type(path) is not str or path.strip() == "":
        msg = "Invalid input: path must be a non-empty string."
        print(msg)
        return msg
    if not os.path.exists(path):
        msg = "File not found: " + path
        print(msg)
        return msg
    if min_cols > max_cols or min_cols < 1:
        msg = "Invalid bounds: check min_cols and max_cols."
        print(msg)
        return msg

    rows = []
    bad = 0

    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for r in reader:
            if len(r) < min_cols or len(r) > max_cols:
                print("Skipping row with bad column count:", r)
                bad = bad + 1
                continue
            clean = [c.strip() for c in r]
            rows.append(clean)

    print("Rows loaded:", len(rows), "| Skipped:", bad)
    return rows


def score_rows(rows, lo=0.0, hi=100.0):
    if type(rows) is not list or len(rows) == 0:
        msg = "Invalid input: rows must be a non-empty list."
        print(msg)
        return msg
    if lo > hi:
        msg = "Invalid bounds: lo cannot exceed hi."
        print(msg)
        return msg

    ok = []
    bad = 0

    for r in rows:
        if type(r) is not list or len(r) < 2:
            print("Skipping malformed row:", r)
            bad = bad + 1
            continue
        name = r[0].strip()
        raw_val = r[1].strip()
        try:
            val = float(raw_val)
        except ValueError:
            print("Skipping non-numeric score for", name, ":", raw_val)
            bad = bad + 1
            continue

        if val < lo or val > hi:
            print("Skipping out-of-range score for", name, ":", val)
            bad = bad + 1
            continue

        ok.append((name, val))

    if len(ok) == 0:
        msg = "No valid scored rows found."
        print(msg)
        return msg

    vals = [x[1] for x in ok]
    summary = {
        "count": len(ok),
        "bad": bad,
        "min": min(vals),
        "max": max(vals),
        "avg": round(sum(vals) / len(vals), 2),
    }
    print("Report summary:", summary)
    return summary


def write_report(path, summary):
    if type(path) is not str or path.strip() == "":
        msg = "Invalid input: path must be a non-empty string."
        print(msg)
        return msg
    if type(summary) is not dict:
        msg = "Invalid input: summary must be a dict."
        print(msg)
        return msg

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("metric,value\n")
        for k in summary:
            f.write(str(k) + "," + str(summary[k]) + "\n")

    print("Wrote report:", path)
    return True


# Boundary & invalid checks using a local sample CSV
sample_csv = "day10_scores.csv"
with open(sample_csv, "w", encoding="utf-8", newline="") as f:
    f.write("alice,0\nbob,50\ncara,100\nbad_low,-5\nbad_high,105\nbad_txt,na\n")

rows = read_rows(sample_csv, min_cols=2, max_cols=2)
if type(rows) is list:
    rep = score_rows(rows, lo=0.0, hi=100.0)
    if type(rep) is dict:
        write_report("day10_report.csv", rep)

read_rows("missing_scores.csv")
score_rows([])