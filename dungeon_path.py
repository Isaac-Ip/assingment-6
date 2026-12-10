#!/usr/bin/env python3
"""
Created by: Isaac Ip
Created on: Dec 2026
This module lets the user enter the dungeon.
"""


from typing import List
import time
import random
import combat_path
import item_path
import trap_path
import shop_path
import stat_path

def dungeon(endings: dict, death: str) -> str:
    """The dungeon() function returns the dungeon ending."""
    active = True
    floor = 1
    path = {}
    path[1] = "enemy room"
    path[2] = "item room"
    path[3] = "trap room"
    path[4] = "unknown room"
    path[5] = "shop room"
    path[6] = "upgrade room"
    path[7] = "boss room"

    hp = 50
    atk = 3
    agi = 5

    print("You enter the dungeon...")
    print("Enter STAT to check current stats before entering a room.")
    time.sleep(1)
    while active:
        print(f"You are now on floor {floor}.")
        path_1 = random.randint(1, 6)
        time.sleep(0.5)
        path_2 = random.randint(1, 6)
        time.sleep(0.5)
        path_3 = random.randint(1, 6)
        time.sleep(0.5)
        question = True

        while question:
            path_choice = input(f"In front of you is A: {path[path_1]}, "
            f"B: {path[path_3]}, and a C: {path[path_3]}. "
            "Which room will you enter?\n")

            match path_choice.upper():
                case "A":
                    print(f"\nYou enter the {path[path_1]}.")
                    question = False
                case "B":
                    print(f"\nYou enter the {path[path_2]}.")
                    question = False
                case "C":
                    print(f"\nYou enter the {path[path_3]}.")
                    question = False
                case "STAT":
                    print(f"\nHP: {hp}   ATK: {atk}   AGI: {agi}\n")
                case _:
                    print("\nInvalid choice. Choice will be made now.")
                    begin = random.randint(1, 3)
                    if begin == 1:
                        begin = "A"
                    if begin == 2:
                        begin = "B"
                    if begin == 3:
                        begin = "C"
        
    
    death = "dungeon"
    endings['7'] = f"You died by a {death}."

    return endings['7']
 