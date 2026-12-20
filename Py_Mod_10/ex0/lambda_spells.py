from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=lambda artifact: artifact["power"],
                  reverse=True)


def power_filter(mages: list[dict[str, Any]],
                 min_power: int) -> list[dict[str, Any]]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}

    max_power = max(mages, key=lambda mage: mage["power"])["power"]
    min_power = min(mages, key=lambda mage: mage["power"])["power"]
    avg_power = round(sum(map(lambda mage: mage["power"], mages))
                      / len(mages), 2)
    return {"max_power": max_power,
            "min_power": min_power,
            "avg_power": avg_power
            }


def main() -> None:
    data = [
        {"name": "Crystal Orb", "power": 85, "type": "Orb"},
        {"name": "Fire Staff", "power": 92, "type": "Staff"}
    ]

    print("Testing artifact sorter...")
    sorted_art = artifact_sorter(data)
    print(f"{sorted_art[0]['name']} ({sorted_art[0]['power']}power) comes"
          f" before {sorted_art[1]['name']} ({sorted_art[1]['power']} power)")

    print("\nTesting spell transformer...")
    transformed_spell = spell_transformer(["fireball", "heal", "shield"])
    print(" ".join(transformed_spell))

    print("\nTesting power filter...")
    print(power_filter(data, 86))

    print("\nTesting mage stats...")
    print(mage_stats(data))


if __name__ == "__main__":
    main()
