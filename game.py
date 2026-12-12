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
    # player stats
    status['lvl'] = 0
    status['boosted_atk'] = 1
    status['boosted_max_hp'] = 1
    status['boosted_agi'] = 1
    status['alive'] = True
    status['exp'] = 0
    status['exp_to_lvl'] = 100

    # base stats
    status['base_hp'] = 100 
    status['base_atk'] = 10
    status['base_agi'] = 5

    # current stats and later updated based on level and equipment
    status['hp'] = 100
    status['max_hp'] = 100
    status['atk'] = 10
    status['agi'] = 5
    status['mp'] = 50
    status['max_mp'] = 50
    status['floor'] = 1

    # inventory
    status['inv'] = {}
    status['inv']['weapon'] = "nothing"
    status['inv']['weapon_boost'] = 0
    status['inv']['helmet'] = "nothing"
    status['inv']['helmet_boost'] = 0
    status['inv']['chest'] = "nothing"
    status['inv']['chest_boost'] = 0
    status['inv']['greaves'] = "nothing"
    status['inv']['greaves_boost'] = 0
    status['inv']['boots'] = "nothing"
    status['inv']['boots_boost'] = 0
    status['inv']['ring'] = "nothing"
    status['inv']['ring_boost'] = 0
    status['inv']['bread'] = 0
    status['inv']['pot'] = 0
    status['gold'] = 0

    # kills for next floor
    status['kills'] = 0
    status['e_kills'] = 0

    # magic and enemy types
    status['mob'] = ""
    status['element'] = {}
    status['element']['type'] = ""
    status['element']['fire'] = 0
    status['element']['ice'] = 0
    status['element']['earth'] = 0
    status['element']['wind'] = 0

    # death and endings
    status['dead'] = ""
    status['endings'] = {}
    status['endings'][1] = "Currently in Item Room"
    status['endings'][2] = f"You were killed by a {status['dead']} monster."
    status['endings'][3] = f"You fell to a {status['dead']} trap."
    status['endings'][4] = "Currently in Shop Room"
    status['endings'][5] = "Currently in Upgrade Room"
    status['endings'][6] = "Currently in Unknown Room"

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
            print("Progress: Different choices lead to different outcomes.\n")
            time.sleep(2)
            print("A question will be asked, with inputs (A, B, C).\n")
            time.sleep(2)
            print("Enter your choice to proceed.\n")
            time.sleep(2)
            print("Combat: You will encounter enemies and traps. "
            "Your choices affect the outcome.\n")
            time.sleep(2)
            print("HP and MP do not regenerate, but potions fill them up.\n")
            time.sleep(2)
            print("Items can be found in item rooms and bought in shop.\n")
            time.sleep(2)
            print("Stat boosts can be purchased in the upgrade room."
            "Keep in mind that upgrades are expensive.\n")
            time.sleep(2)
            print("Spells utilize MP as a source of power.\n")
            time.sleep(2)
            print("Fireball burns enemies over three turns.\n")
            time.sleep(2)
            print("Ice Shard freezes enemies for two turns.\n")
            time.sleep(2)
            print("Earthquake deals and reduces enemy damage.\n")
            time.sleep(2)
            print("Wind blade makes you faster for three turns, "
            "giving you a small chance to strike twice.\n")
            time.sleep(2)
            print("Each element has strengths and weaknesses "
            "against different types of enemies.\n")
            time.sleep(2)
            print("Plan your strategy well to exploit enemy weaknesses.\n")
            time.sleep(2)
            print("Research: Three options are available for this path.\n")
            time.sleep(2)
            print("Studying boosts the chance of finding a cure. \n")
            time.sleep(2)
            print("Repair defends you from the entity's attacks. "
            "Keep in mind that the entity still gets stronger over time.\n")
            time.sleep(2)
            print("Work lets you try to find a working cure for the entity.\n")
            time.sleep(2)
            print("Good luck!\n")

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
                

    # output and reboot the game to try different paths
    print(end)
    time.sleep(1)
    print("Game over.")
    time.sleep(1)
    print("Thanks for playing!")
    time.sleep(1)
    print("Exiting...")
    time.sleep(1)
    print("Just kidding!")
    time.sleep(1)
    print("You probably only played once!")
    time.sleep(1)
    print("That means that you only played one path!")
    time.sleep(1)
    print("Maybe next time you'll try a different path!")
    time.sleep(1)
    print("And that next time will be now!")
    time.sleep(1)
    if __name__ == "__main__":
        main()

# start up the game if this is the first playthrough
if __name__ == "__main__":
    main()
     
