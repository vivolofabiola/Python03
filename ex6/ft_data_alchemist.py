#!/usr/bin/env python3
import random

players = ['Alice', 'bob', 'Charlie',
           'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
cap_players = [player.capitalize() for player in players]

already_cap_players = [player for player in players if player.istitle()]

scores = {player: random.randint(0, 1000) for player in cap_players}

sum_of_values = sum(scores.values())
average = round(sum_of_values / len(scores), 2)

high_scores = {
    player: score
    for player, score in scores.items()
    if score > average
}


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    # list comprehension
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {cap_players}")
    print(f"New list of capitalized names only: {already_cap_players}")
    # dict comprehension
    print(f"\nScore dict: {scores}")
    print(f"Score average is {average}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
