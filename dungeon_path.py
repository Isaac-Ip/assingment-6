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

def dungeon(status: dict) -> str:
    """The dungeon() function returns the dungeon ending."""

    action = ""

    # to transfer to next function
    path = {}
    path[1] = item_path.item
    path[2] = combat_path.enemy
    path[3] = trap_path.trap
    path[4] = shop_path.shop
    path[5] = stat_path.stats
    path[6] = path[random.randint(1, 4)]

    print("You enter the dungeon...")
    print("\nNote: Enter STAT to check current stats before picking a room.\n")
    time.sleep(1)

    while status['alive']:
        # update stats
        status['hp'] = 

        # tell player their current stats
        print(f"You are currently on floor {status['floor']}.\n"
        f"You are level {status['lvl']} "
        f"({status['exp']}/{status['exp_to_lvl']})\n"
        f"You have {status['gold']} gold.")
        time.sleep(0.5)

        # reset a new path and generate different unique rooms
        path[6] = path[random.randint(1, 4)]
        path_1, path_2, path_3 = random.sample(range(1, 7), 3)
        action = ""

        # activate next sequence
        while action.upper() not in ["A", "B", "C"]:
            action = input("\n"
            f"In front of you is A: {status['room'][path_1]}, "
            f"B: {status['room'][path_2]}, and a C: {status['room'][path_3]}. "
            "Which room will you enter?\n")

            match action.upper():
                case "A":
                    print(f"\nYou enter the {status['room'][path_1]}.")
                    status = path[path_1](status)
                    end = status['endings'][path_1]
                case "B":
                    print(f"\nYou enter the {status['room'][path_2]}.")
                    status = path[path_2](status)
                    end = status['endings'][path_2]
                case "C":
                    print(f"\nYou enter the {status['room'][path_3]}.")
                    status = path[path_3](status)
                    end = status['endings'][path_3]
                case "STAT":
                    print(
                    f"\nLVL: {status['lvl']} "
                    f"({status['exp']}/{status['exp_to_lvl']})"
                    f"HP: {status['hp']}/{status['max_hp']}   "
                    f"ATK: {status['atk']}   "  
                    f"AGI: {status['agi']}   "
                    f"MP: {status['mp']}/{status['max_mp']}\n")
                case _:
                    print("\nInvalid choice. Please try again.")

    return end
 