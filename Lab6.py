def age_check(age):
    if age < 18:
        raise ValueError("Age must me 18 or greater")
    return "Pass"

age_check(15)

try:
    age_check(15)
except ValueError as e:
    print(e)