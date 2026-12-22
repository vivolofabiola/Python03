#!/usr/bin/env python3
import sys


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory = {}

    n = len(sys.argv)
    for i in range(1, n):
        item = sys.argv[i]
        parts = item.split(":")
        if len(parts) == 2:
            try:
                name = parts[0]
                quantity = int(parts[1])
                if name in inventory:
                    print(f"Redundant item '{name}' - discarding")
                    continue
                inventory[name] = quantity
            except ValueError as error:
                print(f"Quantity error for '{name}': {error}")
        else:
            print(f"Error - invalid parameter '{item}'")
    print(f"Got inventory: {inventory}")

    names = list(inventory.keys())
    print(f"Item list: {names}")

    total = list(inventory.values())
    total_quantity = sum(total)
    print(f"Total quantity of the {len(inventory)} item/s: {total_quantity}")
    if not inventory:
        print("Inventory is empty")
    else:
        if total_quantity == 0:
            print("Cannot calculate percentages: total quantity is zero")
        else:
            for name in inventory.keys():
                quantity = inventory[name]
                percentage = round(quantity / total_quantity * 100, 1)
                print(f"Item {name} represents {percentage}%")

        most = inventory[names[0]]
        most_name = names[0]
        least = inventory[names[0]]
        least_name = names[0]

        for name in inventory.keys():
            if most < inventory[name]:
                most = inventory[name]
                most_name = name

        for name in inventory.keys():
            if least > inventory[name]:
                least = inventory[name]
                least_name = name

        print(f"Item most abundant: {most_name} with quantity {most}")
        print(f"Item least abundant: {least_name} with quantity {least}")

    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
