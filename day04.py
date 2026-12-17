def analyze_scores(scores):
    if type(scores) is not list:
        msg = "Invalid input: scores must be a list."
        print(msg)
        return msg
    if len(scores) == 0:
        msg = "Invalid input: scores list cannot be empty."
        print(msg)
        return msg
    passed = 0
    failed = 0
    valid_cnt = 0
    valid_sum = 0
    for x in scores:
        if type(x) is bool or (type(x) is not int and type(x) is not float):
            print("Skipping invalid score:", x)
            continue
        if x < 0 or x > 100:
            print("Skipping out-of-range score:", x)
            continue
        valid_cnt = valid_cnt + 1
        valid_sum = valid_sum + x
        if x >= 50:
            passed = passed + 1
            res = "Pass"
        else:
            failed = failed + 1
            res = "Fail"
        print("Score:", x, "->", res)
    if valid_cnt == 0:
        msg = "No valid numeric scores found."
        print(msg)
        return msg
    avg = round(valid_sum / valid_cnt, 2)
    print("Valid:", valid_cnt, "| Pass:", passed, "| Fail:", failed, "| Avg:", avg)
    return avg
def countdown_batch(start, step=1):
    if type(start) is bool or type(start) is not int:
        msg = "Invalid input: start must be a whole number."
        print(msg)
        return msg
    if type(step) is bool or type(step) is not int:
        msg = "Invalid input: step must be a whole number."
        print(msg)
        return msg
    if start < 0 or start > 50:
        msg = "Invalid input: start must be between 0 and 50."
        print(msg)
        return msg
    if step <= 0 or step > 20:
        msg = "Invalid input: step must be between 1 and 20."
        print(msg)
        return msg
    cur = start
    steps = 0
    while cur >= 0:
        print("Count:", cur)
        cur = cur - step
        steps = steps + 1
    print("Done in", steps, "steps.")
    return steps
def summarize_tasks(tasks):
    if type(tasks) is not list:
        msg = "Invalid input: tasks must be a list."
        print(msg)
        return msg
    if len(tasks) == 0:
        msg = "Invalid input: tasks list cannot be empty."
        print(msg)
        return msg
    clean = []
    for t in tasks:
        if type(t) is not str:
            print("Skipping non-string task:", t)
        elif t.strip() == "":
            print("Skipping blank task.")
        else:
            clean.append(t.strip())
    if len(clean) == 0:
        msg = "No valid tasks found."
        print(msg)
        return msg
    idx = 1
    for item in clean:
        print("Task", idx, ":", item)
        idx = idx + 1
    print("Total valid tasks:", len(clean))
    return len(clean)
analyze_scores([49.9, 50, 50.1])
analyze_scores([-10, 105, "80", True])
analyze_scores([])
analyze_scores("not a list")
countdown_batch(0, 1)
countdown_batch(5, 2)
countdown_batch(50, 25)
countdown_batch(-1, 1)
countdown_batch(51, 1)
countdown_batch(10, 0)
summarize_tasks(["Load data", "", "   ", 123, "Train model"])
summarize_tasks([])