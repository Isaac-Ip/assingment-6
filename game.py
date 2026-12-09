#!/usr/bin/env python3
"""
Created by: Isaac Ip
Created on: Dec 2026
This module makes user's dictionary and finds a word.
"""


from typing import List
import combat_path
import item_path
import trap_path
import shop_path
import stat_path
import research_path


def main() -> None:
    """The main() function just calls other functions, returns None."""
    running = True

    # input
    while running:
        start = input("Blightfall\nSelect 1 for START\nSelect 2 for CREDITS")
        if start == "1":
            running = False
        elif start == "2":
            print("Code by Isaac Ip. That's it.")
    
    print("Code by Isaac Ip. That's it.")
           

    # output
    word = input("Type in a word: ")
    if word.upper() in definition:
        print(f"\nThe definition of {word} is: {definition[word.upper()]}.")
    else:
        print("\nThat word is not in the dictionary.")

    print("\nDone.")


if __name__ == "__main__":
    main()
