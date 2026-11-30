def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


test_values = [0, 25, -40]
for value in test_values:
    print(f"{value} C = {celsius_to_fahrenheit(value)} F")
