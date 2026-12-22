#!/usr/bin/env python3

import random

achievements = [
    "Crafting Genius",
    "World Savior",
    "Master Explorer",
    "Collector Supreme",
    "Untouchable",
    "Boss Slayer",
    "Strategist",
    "Speed Runner",
    "Survivor",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Sharp Mind",
    "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    player_achievements = set(
        random.sample(achievements, k=random.randint(1, 14))
        )
    return player_achievements


def main() -> None:
    print("=== Achievement Tracker System ===\n")
    player_1 = gen_player_achievements()
    player_2 = gen_player_achievements()
    player_3 = gen_player_achievements()
    player_4 = gen_player_achievements()

    print(f"Player Alice: {player_1}")
    print(f"Player Laura: {player_2}")
    print(f"Player Luigi: {player_3}")
    print(f"Player David: {player_4}")

    diff_achievements = player_1.union(player_2, player_3, player_4)
    print(f"\nAll distinct achievements: {diff_achievements}")

    common_achievements = player_1.intersection(player_2, player_3, player_4)
    print(f"\nCommon achievements: {common_achievements}\n")

    only_player_1 = player_1.difference(player_2, player_3, player_4)
    print(f"Only Alice has: {only_player_1}")

    only_player_2 = player_2.difference(player_1, player_3, player_4)
    print(f"Only Laura has: {only_player_2}")

    only_player_3 = player_3.difference(player_1, player_2, player_4)
    print(f"Only Luigi has: {only_player_3}")

    only_player_4 = player_4.difference(player_1, player_2, player_3)
    print(f"Only David has: {only_player_4}")

    achievements_set = set(achievements)
    missing_1 = achievements_set.difference(player_1)
    print(f"\nAlice is missing: {missing_1}")
    missing_2 = achievements_set.difference(player_2)
    print(f"Laura is missing: {missing_2}")
    missing_3 = achievements_set.difference(player_3)
    print(f"Luigi is missing: {missing_3}")
    missing_3 = achievements_set.difference(player_3)
    print(f"David is missing: {missing_3}")


if __name__ == "__main__":
    main()
