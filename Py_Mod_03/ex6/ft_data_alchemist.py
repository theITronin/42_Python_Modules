import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")

    players = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory",
               "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")
    players_cap = [player.capitalize() for player in players]
    print(f"New list with all names capitalized: {players_cap}")
    players_only_cap = [player for player in players
                        if player.capitalize() == player]
    print(f"New list of capitalized names only: {players_only_cap}\n")

    scores = {player: random.randint(0, 1000) for player in players_cap}
    print(f"Score dict: {scores}")
    average = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {average}")
    high_scores = {player: score for player, score in scores.items()
                   if score > average}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
