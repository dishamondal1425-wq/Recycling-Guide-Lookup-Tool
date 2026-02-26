import csv

data = [
    ["item", "disposal_method"],
    ["plastic bottle", "Recycle in plastic bin"],
    ["paper", "Recycle in paper bin"],
    ["glass bottle", "Recycle in glass bin"],
    ["battery", "Dispose at e-waste center"],
    ["food waste", "Compost or wet waste bin"],
    ["metal can", "Recycle in metal bin"]
]

with open("recycling_rules.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("CSV file created successfully!")
