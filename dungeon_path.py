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
        # update stats, while is for multiple level-ups though impossible
        while status['exp'] >= status['exp_to_lvl']:
            status['lvl'] += 1
            status['exp'] -= status['exp_to_lvl']
            status['exp_to_lvl'] += 100
        status['hp'] = status['hp'] + status['lvl'] * 10
        status['max_hp'] = status['base_hp'] + status['lvl'] * 10
        status['atk'] = status['base_atk'] + status['lvl'] * 2
        status['agi'] = status['base_agi'] + status['lvl'] * 1

        # tell player their current stats
        print(f"You are currently on floor {status['floor']}.\n"
        f"You are level {status['lvl']} "
        f"({status['exp']}/{status['exp_to_lvl']} XP)\n"
        f"You have {status['gold']} gold.\n"
        f"Equipment:\n"
        f"Weapon: {status['inv']['weapon']}\n"
        f"Helmet: {status['inv']['helmet']}\n"
        f"Chest: {status['inv']['chest']}\n"
        f"Greaves: {status['inv']['greaves']}\n"
        f"Boots: {status['inv']['boots']}\n"
        f"Ring: {status['inv']['ring']}\n")

        time.sleep(0.5)

        # generate 3 unique rooms (1-5 are known, 6 is unknown)
        path_1, path_2, path_3 = random.sample(range(1, 7), 3)
        action = ""

        # activate next sequence
        while action.upper() not in ["A", "B", "C"]:
            action = input(
                f"In front of you is A: {status['room'][path_1]}, "
                f"B: {status['room'][path_2]}, and C: {status['room'][path_3]}. "
                "Which room will you enter?\n"
            )

            if action.upper() in ["A", "B", "C"]:
                # pick which path number the user chose
                if action.upper() == "A":
                    chosen_path = path_1
                elif action.upper() == "B":
                    chosen_path = path_2
                else:
                    chosen_path = path_3

                print(f"\nYou enter the {status['room'][chosen_path]}.")

                # if they picked room 6 (unknown), randomly roll rooms 1-4
                if chosen_path == 6:
                    chosen_path = random.randint(1, 4)
                status = path[chosen_path](status)
                end = status['endings'][chosen_path]

            elif action.upper() == "STAT":
                print(
                f"\nLVL: {status['lvl']} "
                f"({status['exp']}/{status['exp_to_lvl']})"
                f"HP: {status['hp']}/{status['max_hp']}   "
                f"ATK: {status['atk']}   "  
                f"AGI: {status['agi']}   "
                f"MP: {status['mp']}/{status['max_mp']}\n")
            else:
                print("\nInvalid choice. Please try again.")

    return end
 