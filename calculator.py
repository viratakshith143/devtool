def calculate(first_number, operator, second_number):
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ValueError("Cannot divide by zero")
        return first_number / second_number
    raise ValueError("Unsupported operator")


print("10 + 5 =", calculate(10, "+", 5))
print("10 - 5 =", calculate(10, "-", 5))
print("10 * 5 =", calculate(10, "*", 5))
print("10 / 5 =", calculate(10, "/", 5))
