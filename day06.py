def parse_csv_row(row, min_cols=2, max_cols=5):
    if type(row) is not str:
        msg = "Invalid input: row must be a string."
        print(msg)
        return msg
    if row.strip() == "":
        msg = "Invalid input: row cannot be empty."
        print(msg)
        return msg

    parts = row.split(",")
    clean = []
    for p in parts:
        clean.append(p.strip())

    if len(clean) < min_cols or len(clean) > max_cols:
        msg = "Invalid input: column count out of bounds."
        print(msg)
        return msg

    print("Parsed row:", clean)
    return clean


def mask_email(addr):
    if type(addr) is not str:
        msg = "Invalid input: email must be a string."
        print(msg)
        return msg
    text = addr.strip()
    if "@" not in text or "." not in text.split("@")[-1]:
        msg = "Invalid input: email format is invalid."
        print(msg)
        return msg

    user, dom = text.split("@", 1)
    if len(user) == 0:
        msg = "Invalid input: missing username."
        print(msg)
        return msg

    if len(user) == 1:
        masked = "*" + "@" + dom
    else:
        masked = user[0] + "***" + "@" + dom

    print("Email:", text, "-> Masked:", masked)
    return masked


# Boundary & invalid checks
parse_csv_row("a, b")                 # Lower boundary (2 cols)
parse_csv_row("a, b, c, d, e")        # Upper boundary (5 cols)
parse_csv_row("only_one")             # Below lower boundary
parse_csv_row("1, 2, 3, 4, 5, 6")     # Above upper boundary
mask_email("a@example.com")
mask_email("sadhana@example.org")
mask_email("not-an-email")