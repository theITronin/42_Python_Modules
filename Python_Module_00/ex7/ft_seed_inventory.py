def ft_seed_inventory(name: str, amount: int, unit: str) -> None:
    if (unit == "packets"):
        print(f"{name.capitalize()} seeds: {amount} {unit} available")
    elif (unit == "grams"):
        print(f"{name.capitalize()} seeds: {amount} {unit} total")
    elif (unit == "area"):
        print(f"{name.capitalize()} seeds: covers {amount} square meters")
    else:
        print("Unknown unit type")
