#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input("Enter new coordinates as floats "
                            "in format 'x,y,z': ")
        position_parts = coordinates.split(',')
        if len(position_parts) == 3:
            converted_pos = []
            try:
                for pos in position_parts:
                    converted_pos.append(float(pos))
                player_position = (
                    converted_pos[0],
                    converted_pos[1],
                    converted_pos[2]
                )
                return player_position
            except ValueError as error:
                print(f"Error on parameter '{pos}': "
                      f"{error}")
        else:
            print("Invalid Syntax")


def main() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    one_pos = get_player_pos()
    print(f"Got a first tuple: {one_pos}")
    print(f"It includes: X={one_pos[0]}, Y={one_pos[1]}, "
          f"Z={one_pos[2]}")
    distance = math.sqrt(one_pos[0] ** 2 + one_pos[1] ** 2 + one_pos[2] ** 2)
    print(f"Distance to center: {round(distance, 4)}")

    print("\nGet a second set of coordinates")
    two_pos = get_player_pos()
    distance = math.sqrt(
        (one_pos[0] - two_pos[0]) ** 2
        + (one_pos[1] - two_pos[1]) ** 2
        + (one_pos[2] - two_pos[2]) ** 2)
    print(f"Distance between the 2 sets of coordinates: {round(distance, 4)}")


if __name__ == "__main__":
    main()
