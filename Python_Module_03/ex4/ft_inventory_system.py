import sys


def check_repeat(arg: str, inventory: dict[str, int]) -> bool:
    for key in inventory:
        if key == arg:
            return True
    return False


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    for args in sys.argv[1:]:
        arg = args.split(":")
        try:
            if (check_repeat(arg[0], inventory) is True):
                print(f"Redundant item '{arg[0]}' - discarding")
            else:
                inventory[arg[0]] = int(arg[1])
        except ValueError as e:
            print(f"Quantity error for 'key': {e}")
        except IndexError:
            print(f"Error - invalid parameter '{arg[0]}'")
    if (len(inventory) == 0):
        print("Inventory empty")
        return None
    print(f"Got inventory: {inventory}")
    keys = list(inventory.keys())
    print(f"Item list: {keys}")
    print(f"Total quantity of the {len(keys)} items: "
          f"{sum(inventory.values())}")
    max_key = keys[0]
    for key in inventory:
        print(f"""Item {key} represents {round((inventory[key] * 100) /
                sum(dict.values(inventory)),1)}%""")
        if (inventory[key] > inventory[max_key]):
            max_key = key
    min_key = keys[0]
    for key in inventory:
        if (inventory[key] < inventory[min_key]):
            min_key = key
    print(f"Item most abundant: {max_key} with quantity {inventory[max_key]}")
    print(f"Item least abundant: {min_key} with quantity {inventory[min_key]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory {inventory}")


if __name__ == "__main__":
    main()
