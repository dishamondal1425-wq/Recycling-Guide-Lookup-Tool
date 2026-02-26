import csv
from datetime import datetime


def lookup_item(item_name):
    try:
        with open("recycling_rules.csv", "r") as file:
            reader = csv.reader(file)

            header = next(reader)  

            for row in reader:
                if row[0].lower() == item_name.lower():
                    return row[1]

        raise ValueError

    except FileNotFoundError:
        return "Error: CSV file not found."

    except ValueError:
        return "Item not found. Please check the item name."



print("Recycling Guide Lookup Tool")
print("Enter waste item name like this: plastic bottle, paper,glass bottle,battery,food waste,metal can")

item = input("Enter waste item name: ")

result = lookup_item(item)

print("Disposal Method:", result,"\n")
print("Created by Disha Mondal & Piu Biswas.")

current_datetime = datetime.now()
print("Current Date and Time:")
print(current_datetime.strftime("%d-%m-%Y %H:%M:%S"))

