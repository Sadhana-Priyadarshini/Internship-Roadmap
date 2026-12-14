def profile():
    name = input("Enter your name: ")
    track = input("Enter your internship track: ")
    print("Profile -> Name:", name, "| Track:", track)
def convert_temperature():
    c = float(input("Enter temperature in Celsius: "))
    f = (c * 9 / 5) + 32
    print("Temperature in Fahrenheit:", round(f, 2))
def calculate_bill_split():
    total = float(input("Enter total bill amount: "))
    tip = float(input("Enter tip percentage (e.g., 10): "))
    n = int(input("Enter number of people: "))

    total_with_tip = total + (total * tip / 100)
    per_person = total_with_tip / n
    print("Each person pays:", round(per_person, 2))
if __name__ == "__main__":
    print("--- 1. Profile ---")
    profile()
    print("\n--- 2. Temperature Converter ---")
    convert_temperature()
    print("\n--- 3. Bill Splitter ---")
    calculate_bill_split()