#!/usr/bin/env python3
"""
Created by: Isaac Ip
Created on: Dec 2026
This module makes user's dictionary and finds a word.
"""


from typing import List
import time
import random

import research_path
import dungeon_path


def main() -> None:
    """The main() function just calls other functions, returns None."""
    active = True
    action = ""

    # set stats
    status = {}
    status['lvl'] = 0
    status['boosted_atk'] = 1
    status['boosted_max_hp'] = 1
    status['boosted_agi'] = 1
    status['alive'] = True
    status['hp'] = 100
    status['max_hp'] = 100
    status['atk'] = 10
    status['agi'] = 5
    status['mp'] = 50
    status['max_mp'] = 50
    status['floor'] = 1
    status['inv'] = {}
    status['inv']['weapon'] = "empty"
    status['inv']['armor'] = "empty"
    status['inv']['ring'] = "empty"
    status['inv']['bread'] = 0
    status['inv']['pot'] = 0
    status['gold'] = 0
    status['exp'] = 0
    status['exp_to_lvl'] = 100
    status['kills'] = 0
    status['e_kills'] = 0
    status['dead'] = ""
    status['endings'] = {}
    status['endings'][1] = "Research"
    status['endings'][2] = f"You died by a {status['dead']} monster."
    status['endings'][3] = f"You died to a {status['dead']} trap."

    # shows what room options
    status['room'] = {}
    status['room'][1] = "item room"
    status['room'][2] = "enemy room" # includes normal, elite and boss monsters
    status['room'][3] = "trap room"
    status['room'][4] = "shop room"
    status['room'][5] = "upgrade room"
    status['room'][6] = "unknown room"

    # menu
    while active:
        start = input("\nBlightfall\nSelect 1 for START\n"
        "Select 2 for CREDITS\nSelect 3 for INSTRUCTIONS\n")
        if start == "3":
            print("Pick an option from the menu."
            " Different choices lead to different outcomes.")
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
            
    # lil fancy intro text blurb that has a typing effect (no more)
    for char in intro:
        print(char, end="", flush=True)
        time.sleep(0.01)  
    time.sleep(1)

    while action.upper() not in ["A", "B", "C"]:
        action = input("Do you: A - Investigate the ruins, \n"
            "B - Research a cure, or \n"
            "C - or spend the rest of your time with your family \n"
            "and friends, waiting until the 'thing' devours \n"
            "everyone and everything? \n")

        match action.upper():
            case "A":
                print("\nYou investigate the ruins, and go down the hatch. \n")
                end = dungeon_path.dungeon(status)
            case "B":
                print("\nYou head back, helping the research of a cure. \n")
                end = research_path.research(status)
            case "C":
                print("REPLACE SOMETHING HERE")
            case _:
                print("\nInvalid choice. ")
                

    # output
    print(end)


if __name__ == "__main__":
    main()
     
