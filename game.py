#!/usr/bin/env python3
"""
Created by: Isaac Ip
Created on: Dec 2026
This module makes user's dictionary and finds a word.
"""


from typing import List
import time
import random

import combat_path
import item_path
import trap_path
import shop_path
import stat_path
import research_path
import dungeon_path


def main() -> None:
    """The main() function just calls other functions, returns None."""
    active = True
    endings = {}
    endings['combat_path'] = "Combat ending"
    endings['item_path'] = "Item ending"
    endings['trap_path'] = "Trap ending"
    endings['shop_path'] = "Shop ending"
    endings['stat_path'] = "Stat ending"
    endings['research_path'] = "Research ending"
    endings['dungeon_path'] = "Dungeon ending"
    endings['quick_ending'] = "Quick ending"

    # menu
    while active:
        start = input("\nBlightfall\nSelect 1 for START\nSelect 2 for CREDITS\nSelect 3 for INSTRUCTIONS\n")
        if start == "3":
            print("Pick an option from the menu. If you don't pick one, the game will choose for you.")
        elif start == "2":
            print("Code by Isaac Ip. That's it.")
        elif start == "1":
            active = False
            # beginning option
            intro = ("The news broadcast began. Everyone knew what was \n"
                "happening. Just days ago, the world had found what looked \n"
                "like a remnant of a small building. When explorers entered \n"
                "the building, they found jars of a strange liquid, which \n"
                "they recovered and brought back to your small team of bio \n"
                "researchers of a money hungry company. A VIP of the org \n"
                "tells your men to inspect their contents, and in his rush, \n"
                " knocked one of said jars on his pants. The liquid began \n"
                "moving on its own, swallowing the man whole, and seeing \n"
                "this, you ran home, shaking, and a coworker calls you. \n"
                "You pick up the phone, and he says: \"The VIP is in a \n"
                "separate room. The liquid ate him whole, and the thing \n"
                "is growing stronger. The explorers found a hatch in \n"
                "the floor, and no one wants to go down. The glass of the \n"
                "room that contains that... thing, it's cracking. It looks \n"
                "like it might not last another week. And the thing is \n"
                "slowly getting stronger.\" He hangs up, and now you have \n"
                "a choice, but what will you do? \n")
            
    for char in intro:
        print(char, end="", flush=True)
        time.sleep(0.01)  
        
    time.sleep(2)
    begin = input("Do you: A - Investigate the ruins, \n"
        "B - Research a cure, or \n"
        "C - or spend the rest of your time with your family \n"
        "and friends, waiting until the 'thing' devours \n"
        "everyone and everything? \n")

    active = True
    while active:
        match begin.upper():
            case "A":
                print("\nYou investigate the ruins, and go down the hatch. ")
                average = dungeon_path.dungeon(list)
                active = False
            case "B":
                print("\nYou head back, helping the research of a cure. ")
                average = research_path.research(list)
                active = False
            case "C":
                print(endings['quick_ending'])
                active = False
            case _:
                print("\nInvalid choice. Choice will be made now.")
                begin = random.randint(1, 3)
                if begin == 1:
                    begin = "A"
                if begin == 2:
                    begin = "B"
                if begin == 3:
                    begin = "C"
                

    # output
    print("\nDone.")


if __name__ == "__main__":
    main()
     
