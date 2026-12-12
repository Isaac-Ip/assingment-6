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
    time.sleep(1)

    # reset base enemy stats and type
    enemy_hp = 20
    enemy_atk = 5
    elite_boost = 2
    boss_boost = 6

    if status['kills'] >= 10 and status['e_kills'] >= 2:
        status['dead'] = "boss"
    else:
        # weighted random choice for enemy type
        status['dead'] = status['mob'] = random.choices(
            ["normal", "elite"], [0.8, 0.2])[0]
            
    status['element']['type'] = random.choices(
            ["fire", "water", "earth", "wind"],
            [0.25, 0.25, 0.25, 0.25])[0]

    # set enemy stats based on type and floor
    if status['dead'] == "normal":
        enemy_hp = (enemy_hp + 5 * status['floor'] + random.randint(-2, 2))
        enemy_atk = (enemy_atk + 2 * status['floor']  + random.randint(-2, 2))
    elif status['dead'] == "elite":
        enemy_hp = (enemy_hp + 5 * status['floor']
         + random.randint(-5, 5)) * elite_boost
        enemy_atk = (enemy_atk + 2 * status['floor']
         + random.randint(-2, 2)) * elite_boost
    elif status['mob'] == "boss":
        enemy_hp = (enemy_hp + 5 * status['floor']
         + random.randint(-5, 5)) * boss_boost
        enemy_atk = (enemy_atk + 2 * status['floor']
         + random.randint(-2, 2)) * boss_boost

    print(f"You encountered a {status['mob']} "
    f"{status['element']['type']} monster!")

    # combat interactions
    while status['alive'] and enemy_hp > 0 and status['hp'] > 0: 
        # show current combat stats for both parties
        print(f"\nEnemy HP: {enemy_hp}, Enemy ATK: {enemy_atk}, "
         f"Enemy Type: {status['element']['type']}")
        time.sleep(0.5)
        print(f"Your HP: {status['hp']}/{status['max_hp']}, "
        f"Your ATK: {status['atk']}, "
        f"Your MP: {status['mp']}/{status['max_mp']}\n")
        time.sleep(0.5)

        # prompt the player for their action during combat
        action = input("Do you A: attack, B: use magic, or C: use an item? ")

        # attack action
        if action.upper() == "A":
            print(f"You attack for {status['atk']} damage.")
            enemy_hp -= status['atk']
            time.sleep(0.5)
            if enemy_hp <= 0:
                print("You defeated the enemy!")
                print("You gained experience and gold for killing the enemy.")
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
            else:
                print(f"You take {enemy_atk} damage.")
                status['hp'] -= enemy_atk
                time.sleep(0.5)
                if status['hp'] <= 0:
                    status['alive'] = False

        # magic usage action
        elif action.upper() == "B":
            # show the player their available spells
            print(f"You have {status['mp']}/{status['max_mp']} MP.")
            print(f"Spells use at least 10 MP per cast.")
            if status['mp'] < 10:
                print("You do not have enough MP for any spell. "
                "Action canceled.")
            else:
                # prompt the player to choose a spell to use
                action = input(
                "Do you use A: fireball - 15MP, "
                "B: ice shard - 10MP, "
                "C: earthquake - 25MP, or "
                "D: wind blade - 20MP? "
                "Enter anything else to cancel.")
                match action.upper():
                    case "A":
                        if status['mp'] < 15:
                            print("Not enough MP for fireball. Action canceled.")
                        else:
                            status['mp'] -= 15
                            status['element']['type'] = "fire"
                            status['element']['fire'] = 3
                    case "B":
                        if status['mp'] < 10:
                            print("Not enough MP for ice shard. Action canceled.")
                        else:
                            status['mp'] -= 10
                            status['element']['type'] = "ice"
                            status['element']['ice'] = 2
                    case "C":
                        if status['mp'] < 25:
                            print("Not enough MP for earthquake. Action canceled.")
                        else:
                            status['mp'] -= 25
                            status['element']['type'] = "earth"
                            status['element']['earth'] = 4
                    case "D":
                        if status['mp'] < 20:
                            print("Not enough MP for wind blade. Action canceled.")
                        else:
                            status['mp'] -= 20
                            status['element']['type'] = "wind"
                            status['element']['wind'] = 3
                    case _:
                        print("Spell usage canceled.")
                    

        # item usage action
        elif action.upper() == "C":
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
                            status["hp"] = min(status['max_hp'], status['hp']
                            + int(status["max_hp"] * 0.1))
                    case "B":
                        if status['inv']['pot'] <= 0:
                            print("No potions left. Action canceled.")
                        else:
                            status['inv']['pot'] -= 1
                            status["mp"] = min(status['max_mp'], status['mp']
                            + int(status["max_mp"] * 0.1))
                    case _:
                        print("Item usage canceled.")
        else:
            print("Invalid action. Please try again.")
            

    return status