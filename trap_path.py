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

def trap(status: dict) -> str:
    """The trap() function returns the trap room outcome."""
    
    status['dead'] = "spikes"
    status['alive'] = False

    return status
 