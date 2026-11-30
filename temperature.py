def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


print("0 C =", celsius_to_fahrenheit(0), "F")
print("25 C =", celsius_to_fahrenheit(25), "F")
print("-40 C =", celsius_to_fahrenheit(-40), "F")
