#!/usr/bin/env python3

import sys


def main() -> None:

    print("=== Command Quest ===")

    print("Program name:", sys.argv[0])
    if len(sys.argv) < 2:
        print("No arguments provided!")
    else:
        print("Arguments received:", len(sys.argv[1:]))
        for arg in sys.argv[1:]:
            print(f"Argument {len(sys.argv[1:])}:", arg)
    print("Total arguments:", len(sys.argv))


if __name__ == "__main__":
    main()
