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


def item(status: dict) -> str:
    """The item() function returns the item room outcome."""
    
    # select two random items from the room and reset choice
    choice = ""
    print("Two items are found in the room.")

    # generate consumable item
    item_1 = random.choice(['pot', 'bread'])
    if item_1 == 'pot':
        item_1_opt = 'Potion'
    elif item_1 == 'bread':
        item_1_opt = 'Bread'

    # generate non-consumable item
    item_2 = random.choice(['weapon', 'armor', 'ring'])

    # generate type of material for the non-consumable item
    if item_2 == 'weapon':
        material = random.choice(['Iron', 'Steel', 'Bronze'])
        stat_up = "ATK"
    if item_2 == 'armor':
        material = random.choice(['Leather', 'Chainmail', 'Plate'])
        stat_up = "DEF"
    elif item_2 == 'ring':
        material = random.choice(['Gold', 'Silver', 'Copper'])
        stat_up = "AGI"

    # generate weapon details if the non-consumable item is a weapon
    if item_2 == 'weapon':
        weapon_class = random.choices(
            ["light", "medium", "heavy"], [0.5, 0.35, 0.15])[0]
        if weapon_class == "light":
            weapon_type = random.choice(['Dagger', 'Gauntlets',
            'Brass Knuckles', 'Nunchucks', 'Chakram'])
            stats = random.randint(1, 5)
        elif weapon_class == "medium":
            weapon_type = random.choice(['Longsword', 'Katana', 'Scimitar',
            'Rapier', 'Shortsword', 'Tomahawk', 'Staff', 'Scythe'])
            weapon_stats = random.randint(6, 10)
        elif weapon_class == "heavy":
            weapon_type = random.choice(['Greatsword', 'Claymore', 'Halberd',
            'Mace', 'Spear', 'Trident', 'Battleaxe'])
            weapon_stats = random.randint(11, 15)
        item_2_opt = f"{material} {weapon_type} (+{weapon_stats} {stat_up})"

    # generate armor details if the non-consumable item is armor
    if item_2 == 'armor':
        armor_type = random.choice(['helmet', 'chestplate', 'greaves',
        'boots'])
        if armor_type == 'helmet':
            helm_type = random.choice(['Bascinet Helm', 'Great Helm',
            'Armet Helm'])
            armor_stats = random.randint(3, 7)
            item_2_opt = f"{material} {helm_type} (+{armor_stats} {stat_up})"
        elif armor_type == 'chestplate':
            chest_type = random.choice(['Cuirass', 'Breastplate',
            'Munitions Armor'])
            armor_stats = random.randint(10, 15)
            item_2_opt = f"{material} {chest_type} (+{armor_stats} {stat_up})"
        elif armor_type == 'greaves':
            greave_type = random.choice(['Greaves', 'Cuisses',
            'Leggings'])
            armor_stats = random.randint(8, 12)
            item_2_opt = f"{material} {greave_type} (+{armor_stats} {stat_up})"
        elif armor_type == 'boots':
            boot_type = random.choice(['Sabatons', 'Gaiters', 'Boots'])
            armor_stats = random.randint(2, 5)
            item_2_opt = f"{material} {boot_type} (+{armor_stats} {stat_up})"
        
        
        # set item 2 to the appropriate slot in the inventory

    # generate ring details if the non-consumable item is a ring
    if item_2 == 'ring':
        ring_stats = random.randint(2, 5)
        item_2_opt = f"{material} Ring (+{ring_stats} {stat_up})"

    while choice.upper() not in ["A", "B"]:
        choice = input("Choose an item to pick: "
        f"A: {item_1}      B: {item_2_opt}\n")
        if choice.upper() == "A":
            print(f"You got 1 {item_1}.")
            if item_1 == 'pot':
                status['inv']['pot'] += 1
            elif item_1 == 'bread':
                status['inv']['bread'] += 1
        elif choice.upper() == "B":
            if item_2 == 'armor':
                if item_2 == 'weapon':
                    status['inv']['weapon'] = item_2_opt
                    status['inv']['weapon_boost'] = weapon_stats
                if item_2 == 'armor':
                    if armor_type == 'helmet':
                        status['inv']['helmet'] = item_2_opt
                        status['inv']['helmet_boost'] = armor_stats
                    elif armor_type == 'chestplate':
                        status['inv']['chest'] = item_2_opt
                        status['inv']['chest_boost'] = armor_stats
                    elif armor_type == 'greaves':
                        status['inv']['greaves'] = item_2_opt
                        status['inv']['greaves_boost'] = armor_stats
                    elif armor_type == 'boots':
                        status['inv']['boots'] = item_2_opt
                        status['inv']['boots_boost'] = armor_stats
                if item_2 == 'ring':
                    status['inv']['ring'] = item_2_opt
                    status['inv']['ring_boost'] = ring_stats
        else:
            print("Invalid choice. Please try again.")

    return status
 