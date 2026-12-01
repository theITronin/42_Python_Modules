import random


def get_player_achievements(achievements: list[str]) -> set[str]:
    k = random.randint(1, len(achievements))
    player_set = set(random.sample(achievements, k))
    return (player_set)


def main() -> None:
    print("=== Achievement Tracker System ===")
    achievements = ["Crafting Genius", "World Savior", "Master Explorer",
                    "Collector Supreme", "Untouchable", "Boss Slayer",
                    "Strategist", "Speed Runner", "Treasure Hunter",
                    "First Steps", "Sharp Mind"]
    alice = set(get_player_achievements(achievements))
    bob = set(get_player_achievements(achievements))
    charlie = set(get_player_achievements(achievements))
    dylan = set(get_player_achievements(achievements))
    print(f"\nPlayer Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print(f"\nAll distinct achievements: {alice | bob | charlie | dylan}")
    print(f"\nCommon achievements: {alice & bob & charlie & dylan}")
    print(f"\nOnly Alice has: {alice - (bob | charlie | dylan)}")
    print(f"Only Bob has: {bob - (alice | charlie | dylan)}")
    print(f"Only Charlie has: {charlie - (bob | alice | dylan)}")
    print(f"Only Dylan has: {dylan - (bob | charlie | alice)}")
    all_achievements = set(achievements)
    print(f"\nAlice is missing: {all_achievements - alice}")
    print(f"Bob is missing: {all_achievements - bob}")
    print(f"Charlie is missing: {all_achievements - charlie}")
    print(f"Dylan is missing: {all_achievements - dylan}")


if __name__ == "__main__":
    main()
