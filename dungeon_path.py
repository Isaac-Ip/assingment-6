#!/usr/bin/env python3
"""
Created by: Isaac Ip
Created on: Dec 2026
This module calculates the average of the user's marks.
"""


from typing import List


def average_of_marks(array_of_numbers: List[int]) -> float:
   """The sum_of_numbers() function calculates the average of the user's marks,
   returns the sum as int."""

   average = 0

   for counter in array_of_numbers:
       average += counter

   average = average / len(array_of_numbers)

   return average

