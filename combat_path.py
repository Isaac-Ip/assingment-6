#!/usr/bin/env python3
"""
Created by: Isaac Ip
Created on: Dec 2026
This module lets the user enter the dungeon.
"""


from typing import List
import time
import random


def enemy(status: dict) -> str:
    """The enemy() function returns the enemy room outcome."""
    print("You encountered a monster!")
    time.sleep(1)

    # reset base enemy stats and type
    enemy_hp = 20
    enemy_atk = 5
    elite_boost = 2
    boss_boost = 6

    if status['kills'] >= 10 and status['e_kills'] >= 2:
        status['mob'] = "boss"
    else:
        # weighted random choice for enemy type
        status['mob'] = random.choices(["normal", "elite"], [0.8, 0.2])[0]

    # set enemy stats based on type and floor
    if status['mob'] == "normal":
        enemy_hp = (enemy_hp + 5 * status['floor'] + random.randint(-2, 2))
        enemy_atk = (enemy_atk + 2 * status['floor']  + random.randint(-2, 2))
    elif status['mob'] == "elite":
        enemy_hp = (enemy_hp + 5 * status['floor']
         + random.randint(-5, 5)) * elite_boost
        enemy_atk = (enemy_atk + 2 * status['floor']
         + random.randint(-2, 2)) * elite_boost
    elif status['mob'] == "boss":
        enemy_hp = (enemy_hp + 5 * status['floor']
         + random.randint(-5, 5)) * boss_boost
        enemy_atk = (enemy_atk + 2 * status['floor']
         + random.randint(-2, 2)) * boss_boost

    # combat interactions
    while status['alive'] and enemy_hp > 0 and status['hp'] > 0: 
        # show current combat stats for both parties
        combat = True
        print(f"Enemy HP: {enemy_hp}, Enemy ATK: {enemy_atk}")
        time.sleep(1)
        print(f"Your HP: {status['hp']}, Your ATK: {status['atk']}")
        time.sleep(1)

        # prompt the player for their action during combat
        while combat:
            action = input("Do you A: attack, or B: use an item? ")
            # attack action
            if action.upper() == "A":
                print(f"You attack for {status['atk']} damage.")
                enemy_hp -= status['atk']
                if enemy_hp <= 0:
                    print("You defeated the enemy!")
                    status['kills'] += 1
                    status['exp'] += 10
                    status['gold'] += random.randint(5, 15)
                    # additional rewards for defeating elite enemies
                    if status['mob'] == "elite":
                        status['e_kills'] += 1
                        status['exp'] += 20
                        status['gold'] += random.randint(10, 20)
                    # boss enemies
                    if status['mob'] == "boss":
                        status['b_kills'] += 1
                        status['exp'] += 50
                        status['gold'] += random.randint(20, 50)
                        status['floor'] += 1
                        status["kills"] += 1
                        status['e_kills'] += 1
                        while action.upper() not in ["A", "B"]:
                            action = input(
                            "A staircase leads to the next floor. "
                            "Do you A: rush down the staircase (+ATK), "
                            "or B: rest before descending (full heal)? ")
                            match action.upper():
                                case "A":
                                    status['atk'] += 5
                                case "B":
                                    status['hp'] = status['max_hp']
                                case _:
                                    print("Invalid choice. Action canceled.")
                    combat = False
                else:
                    print(f"You take {enemy_atk} damage.")
                    status['hp'] -= enemy_atk
                    if status['hp'] <= 0:
                        combat = False
                        status['alive'] = False

            # item usage action
            elif action.upper() == "B":
                # show the player their available items
                    print(f"You have {status['inv']['bread']}"
                    " Bread (+10% HP).")
                    print(f"You have {status['inv']['pot']}"
                    " Potion(s) (+10% MP).")

                # prompt the player to choose an item to use
                if status['inv']['bread'] <= 0 and status['inv']['pot'] <= 0:
                    print("You have no items to use. Action canceled.")
                else:
                    action = input("Do you use A: bread,"
                    " or B: potion? Enter anything else to cancel.")
                    match action.upper():
                        case "A":
                            if status['inv']['bread'] <= 0:
                                print("No bread left. Action canceled.")
                            else:
                                status['inv']['bread'] -= 1
                                status["hp"] = min(status["max_hp"], status["hp"]
                                + int(status["max_hp"] * 0.1))
                        case "B":
                            if status['inv']['pot'] <= 0:
                                print("No potions left. Action canceled.")
                            else:
                                status['inv']['pot'] -= 1
                                status["mp"] = min(status["max_mp"], status["mp"]
                                + int(status["max_mp"] * 0.1))
                        case _:
                            print("Item usage canceled.")
            else:
                print("Invalid action. Please try again.")

    return status