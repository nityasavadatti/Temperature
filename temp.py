import sys

if len(sys.argv) == 2:
    temp = float(sys.argv[1])
else:
    temp = float(input("Enter temperature in °C: "))

if temp < 15:
    print("Cold")
elif 15 <= temp <= 30:
    print("Normal")
else:
    print("Hot")
