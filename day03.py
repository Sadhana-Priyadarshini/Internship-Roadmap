def calculate_grade(score):
    if type(score) is bool or (type(score) is not int and type(score) is not float):
        message = "Invalid input: score must be a number between 0 and 100."
        print(message)
        return message
    if score < 0 or score > 100:
        message = "Invalid input: score must be between 0 and 100."
        print(message)
        return message
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print("Score:", score, "-> Grade:", grade)
    return grade
def calculate_fee(age):
    if type(age) is not int:
        message = "Invalid input: age must be a whole number."
        print(message)
        return message
    if age < 0 or age > 120:
        message = "Invalid input: age must be between 0 and 120."
        print(message)
        return message
    if age < 18:
        fee = 500
    elif age == 18:
        fee = 750
    else:
        fee = 1000
    print("Age:", age, "-> Fee:", fee)
    return fee
def check_eligibility(attendance):
    if type(attendance) is bool or (type(attendance) is not int and type(attendance) is not float):
        message = "Invalid input: attendance must be a number between 0 and 100."
        print(message)
        return message
    if attendance < 0 or attendance > 100:
        message = "Invalid input: attendance must be between 0 and 100."
        print(message)
        return message
    if attendance < 75:
        status = "Not Eligible"
    elif attendance == 75:
        status = "Eligible (Borderline)"
    else:
        status = "Eligible"
    print("Attendance:", attendance, "-> Eligibility:", status)
    return status
# Grade boundary checks around 90 (below, equal to, above)
calculate_grade(89.9)
calculate_grade(90)
calculate_grade(90.1)
calculate_grade(-5)
calculate_grade(105)
calculate_grade("85")
# Fee boundary checks around 18 (below, equal to, above)
calculate_fee(17)
calculate_fee(18)
calculate_fee(19)
calculate_fee(-1)
calculate_fee(18.5)
calculate_fee("18")
# Eligibility boundary checks around 75 (below, equal to, above)
check_eligibility(74.9)
check_eligibility(75)
check_eligibility(75.1)
check_eligibility(-10)
check_eligibility(120)
check_eligibility("75%")