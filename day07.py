import json
import os


def save_summary(path, data):
    if type(path) is not str or path.strip() == "":
        msg = "Invalid input: path must be a non-empty string."
        print(msg)
        return msg
    if type(data) is not dict:
        msg = "Invalid input: data must be a dict."
        print(msg)
        return msg

    folder = os.path.dirname(path)
    if folder != "" and not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print("Saved JSON to:", path)
    return True


def load_summary(path):
    if type(path) is not str or path.strip() == "":
        msg = "Invalid input: path must be a non-empty string."
        print(msg)
        return msg
    if not os.path.exists(path):
        msg = "File not found: " + path
        print(msg)
        return msg

    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if content == "":
        msg = "Invalid file: JSON content is empty."
        print(msg)
        return msg

    try:
        obj = json.loads(content)
    except ValueError:
        msg = "Invalid file: malformed JSON."
        print(msg)
        return msg

    print("Loaded keys:", list(obj.keys()))
    return obj


# Checks (writes to a temporary file inside current folder)
sample_path = "day07_sample.json"
save_summary(sample_path, {"day": 7, "status": "ok"})
load_summary(sample_path)
load_summary("missing_file.json")
load_summary("")