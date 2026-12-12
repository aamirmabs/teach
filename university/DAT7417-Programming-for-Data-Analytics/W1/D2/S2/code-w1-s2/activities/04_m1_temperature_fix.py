# M1: Temperature Converter. This file has 3 bugs. Fix one at a time.
# Check: 0 should give 32.0F and 100 should give 212.0F.
celsius = input("Temperature in C: ")
fahrenheit = celsius * 9 / 5 - 32
print("{celsius}C is {fahrenheit:.1f}F")
