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

    # shows what room options
    room = {}
    room[1] = "enemy room" # includes normal, elite and boss monsters
    room[2] = "item room"
    room[3] = "trap room"
    room[4] = "shop room"
    room[5] = "upgrade room"
    room[6] = "unknown room"

    # to transfer to next function
    path = {}
    path[1] = combat_path.enemy
    path[2] = item_path.item
    path[3] = trap_path.trap
    path[4] = shop_path.shop
    path[5] = stat_path.stats
    path[6] = path[random.randint(1, 4)]

    status = {}
    status['lvl'] = 0
    status['boosted_atk'] = 1
    status['boosted_max_hp'] = 1
    status['boosted_agi'] = 1
    status['alive'] = True
    status['hp'] = 50
    status['max_hp'] = 50
    status['atk'] = 3
    status['agi'] = 5
    status['mana'] = 50
    status['max_mana'] = 50
    status['floor'] = 1
    status['inventory'] = {}
    status['inventory']['weapon'] = "empty"
    status['inventory']['armor'] = "empty"
    status['inventory']['ring'] = "empty"
    status['inventory']['bread'] = 0
    status['inventory']['whetstone'] = 0
    status['gold'] = 0
    status['exp'] = 0
    status['exp_to_lvl'] = 100

    print("You enter the dungeon...")
    print("\nNote: Enter STAT to check current stats before entering a room.\n")
    time.sleep(1)

    while status['alive']:
        print(f"You are now on floor {status['floor']}.")
        time.sleep(0.5)

        # reset a new path
        path[6] = path[random.randint(1, 4)]

        # generate different unique rooms
        path_1, path_2, path_3 = random.sample(range(1, 7), 3)

        # activate next sequence
        question = True

        while question:
            path_choice = input(f"In front of you is A: {room[path_1]}, "
            f"B: {room[path_2]}, and a C: {room[path_3]}. "
            "Which room will you enter?\n")

            match path_choice.upper():
                case "A":
                    print(f"\nYou enter the {room[path_1]}.")
                    status = path[path_1](status)
                    question = False
                case "B":
                    print(f"\nYou enter the {room[path_2]}.")
                    status = path[path_2](status)
                    question = False
                case "C":
                    print(f"\nYou enter the {room[path_3]}.")
                    status = path[path_3](status)
                    question = False
                case "STAT":
                    print(
                    f"\nLVL: {status['lvl']} "
                    f"({status['exp']}/{status['exp_to_lvl']})"
                    f"HP: {status['hp']}/{status['max_hp']}   "
                    f"ATK: {status['atk']}   "  
                    f"AGI: {status['agi']}   "
                    f"MANA: {status['mana']}/{status['max_mana']}\n")
                case _:
                    print("\nInvalid choice. Choice will be made now.")
                    begin = random.randint(1, 3)
                    if begin == 1:
                        begin = "A"
                    elif begin == 2:
                        begin = "B"
                    elif begin == 3:
                        begin = "C"
        
    
    death = "dungeon"
    endings['7'] = f"You died by a {death}."

    return endings['7']
 