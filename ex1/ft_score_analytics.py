#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    if len(sys.argv) < 2:
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return

    scores: list[str] = sys.argv[1:]
    valid_scores: list[int] = []
    for score in scores:
        try:
            new_score = int(score)
            valid_scores.append(new_score)
        except ValueError:
            print(f"Invalid parameter: '{score}'")
    if not valid_scores:
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return

    players = len(valid_scores)
    sum_scores = sum(valid_scores)
    average = sum_scores / len(valid_scores)
    high_score = max(valid_scores)
    low_score = min(valid_scores)
    score_range = high_score - low_score

    print("Scores processed:", valid_scores)
    print("Total players:", players)
    print("Total score:", sum_scores)
    print("Average score:", average)
    print("High score:", high_score)
    print("Low score:", low_score)
    print("Score range:", score_range)


if __name__ == "__main__":
    main()
