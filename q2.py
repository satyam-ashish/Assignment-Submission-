# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


# Fahrenheit to Celsius
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


# Celsius to Kelvin
def celsius_to_kelvin(celsius):
    return celsius + 273.15


# Example usage
print(celsius_to_fahrenheit(25))  # 77.0
print(fahrenheit_to_celsius(98.6))  # 37.0
print(celsius_to_kelvin(25))       # 298.15