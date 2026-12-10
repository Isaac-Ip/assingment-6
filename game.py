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
import dungeon_path


def main() -> None:
    """The main() function just calls other functions, returns None."""
    running = True
    endings = {}
    endings[combat_path] = "Combat ending"
    endings[item_path] = "Item ending"
    endings[trap_path] = "Trap ending"
    endings[shop_path] = "Shop ending"
    endings[stat_path] = "Stat ending"
    endings[research_path] = "Research ending"
    endings[dungeon_path] = "Dungeon ending"
    endings[quick_ending] = "Quick ending"

    # menu
    while running:
        start = input("Blightfall\nSelect 1 for START\nSelect 2 for CREDITS\n")
        if start == "2":
            print("Code by Isaac Ip. That's it.")
        elif start == "1":
            # beginning option
            print("The news broadcast began. Everyone knew what was happening. "
                "Just a week ago, the world had found what looked like a "
                "remnant of a small building. When explorers entered the "
                "building, they found bottles of a strange liquid, which they "
                "recovered and brought back to you and your team of bio "
                "researchers of a money hungry company. One VIP of the company "
                "tells your people to inspect their contents, and in his rush, "
                " knocked one of said bottles on his pants. The liquid started "
                "moving on its own, swallowing the man whole, and seeing this, "
                "you ran. You went home, shaking, and a coworker calls you. "
                "You pick up the phone, and he says: \"The VIP is in a "
                "separate room. The liquid consumed him whole, and the thing "
                "is growing stronger. The explorers found a hatch under "
                "the building, and no one wants to go down. The glass of the "
                "room that contains that... thing, it's cracking. It looks "
                "like it might not last another week. And the thing is "
                "slowly getting stronger.\" He hangs up, and now you have "
                "a choice, but what will you do? ")

    begin = input("Do you: A - Investigate the ruins, B - Research a cure, "
        "or C - or spend the rest of your time with your family and friends, "
        "waiting until the 'thing' devours everyone and everything? \n")

    match begin.upper():
        case "A":
            average = dungeon(list)
        case "B":
            average = research(list)
        case "C":
            print(endings[quick_ending])
        case _:
            average = average_of_marks(list)

    # output
    print("\nDone.")


if __name__ == "__main__":
    main()
     
