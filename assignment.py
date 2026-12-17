import json

from math import ceil

def parse_line(line):
    line = line.strip("\n")
    parts = line.split(",")

    if len(parts) != 2:
        raise ValueError("expected 2 values") 
    
    coffee = parts[0].strip().lower()
    grams = parts[1].strip()

    if not grams.isdigit():
        raise ValueError("grams must be a whole number")

    grams_int = int(grams)
    if grams_int < 1 or grams_int > 1000:
        raise ValueError("grams must be from 1 to 1000")
    return (coffee, grams_int)

def trips_needed(grams):
    return ceil(grams / 500)

def load_totals(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    
totals = load_totals("totals.json")
lines = []
found = True

try:
    with open("today.csv", "r") as file:
        file.readline()
        lines = file.readlines()

except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_grams = 0
    errors = []

for line_number, line in enumerate(lines, start=2):
    if not line.strip():
        continue

    try:
        coffee, grams = parse_line(line)

        totals[coffee] = totals.get(coffee, 0) + grams
        today_grams += grams
        accepted += 1

    except ValueError as error:
        rejected += 1
        errors.append(f"Line {line_number}: {error}")    

    with open("errors.txt", "w") as file:
        for error in errors:
            file.write(error + "\n")

        with open("totals.json", "w") as file:
            json.dump(totals, file, indent=2)

        with open("history.txt", "a") as file:
            file.write(f"Accepted: {accepted}, Rejected: {rejected}, Today grams: {today_grams}\n")

print(f"Accepted orders: {accepted}")
print(f"Rejected orders: {rejected}")
print(f"Today's grams: {today_grams}")
print(f"Courier trips needed: {trips_needed(today_grams)}")

print("Totals:")

if totals:
    for coffee, grams in totals.items():
        print(f"  {coffee}: {grams}")
else:
    print("Totals: none")

if totals:
    top_coffee = max(totals, key=totals.get)
    print(f"Top coffee: {top_coffee}")
else:
    print("Top coffee: none")
