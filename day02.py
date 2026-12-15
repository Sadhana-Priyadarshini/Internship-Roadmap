def parse_and_sum(int_text, float_text):
    int_val = int(int_text)
    float_val = float(float_text)
    return int_val + float_val
def round_off(value, places):
    return round(value, places)
def format(tag):
    cleaned = tag.strip().lower()
    return "Tag: " + cleaned
def percentage_change(old_val, new_val):
    return ((new_val - old_val) / old_val) * 100
def km_to_miles(km):
    return km * 0.621371
def hours_to_minutes(hours):
    return hours * 60
def split_blocks(total_items, block_size):
    full_blocks = total_items // block_size
    remainder = total_items % block_size
    return [full_blocks, remainder]
def format_unit_cost(label, total_cost, units):
    per_unit = round(total_cost / units, 2)
    return label.strip() + " -> $" + str(per_unit) + " per unit"
def run_all_checks():
    assert parse_and_sum("10", "2.5") == 12.5
    assert round_off(3.14159, 2) == 3.14
    assert format("  GenAI_Prompt  ") == "Tag: genai_prompt"
    assert round(percentage_change(200, 250), 1) == 25.0
    assert round(km_to_miles(10), 2) == 6.21
    assert hours_to_minutes(2.5) == 150.0
    assert split_blocks(17, 5) == [3, 2]
    assert format_unit_cost("  API Calls ", 12.5, 5) == "API Calls -> $2.5 per unit"
    print("All 8 Assertions Passed!")
if __name__ == "__main__":
    run_all_checks()