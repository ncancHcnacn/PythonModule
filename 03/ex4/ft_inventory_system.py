import sys


def arg_getter(arg: str, inv: dict) -> dict:
    if len(arg.split(":")) != 2:
        raise ValueError(f"Invalid parameter '{arg}'")
    key, value = arg.split(":")
    if key == "":
        raise ValueError(f"Invalid parameter '{arg}'")
    try:
        casted_value = int(value)
    except ValueError as error:
        raise ValueError(f"Quantity error for '{key}': {error}")
    if casted_value <= 0:
        raise ValueError(f"Quantity error for '{key}': quantity is negative")
    if key in inv:
        raise ValueError(f"Reduntant item '{key}' - discarding")
    inv.update({key: casted_value})
    return inv


def display_max(inv: dict) -> None:
    max = 0
    for i in inv:
        if inv[i] > max:
            max = inv[i]
    for j in inv:
        if inv[j] == max:
            print(f"Item most abundant: {j} with quantity {inv[j]}")
            return


def display_min(inv: dict) -> None:
    min = 100000000000
    for i in inv:
        if inv[i] < min:
            min = inv[i]
    for j in inv:
        if inv[j] == min:
            print(f"Item least abundant: {j} with quantity {inv[j]}")


def display_inventory_stats(inv: dict) -> None:
    print(f"Got inventory: {inv}")
    print(f"Item list: {list(inv)}")
    print(f"Total quantity of the {len(inv)} items: {sum(inv.values())}")
    total = sum(inv.values())
    for i in inv:
        print(f"Item {i} represents {round((inv[i] / total * 100),1)}%")


def main() -> None:
    if len(sys.argv) == 1:
        print("Usage: python3 ft_inventory_system.py <key:value> ...")
        return
    inv: dict = {}
    print("=== Inventory System Analysis ===")
    for arg in sys.argv[1:]:
        try:
            arg_getter(arg, inv)
        except ValueError as error:
            print(f"Error - {error}")
    display_inventory_stats(inv)
    display_max(inv)
    display_min(inv)
    inv.update({"magic_item": 1})
    print(f"Updated inventory: {inv}")


if __name__ == "__main__":
    main()
