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


def main() -> None:
   """The main() function just calls other functions, returns None."""

   list = []
   average = 0
   mark = ""
   running = True

   # input
   while running:
       mark = input("What is your mark: ")
       if mark.upper() != "STOP":
           try:
               check = int(mark)
           except ValueError:
               print("Invalid input.")
           else:
               if  check >= 0 and check <= 100:
                   list.append(check)
               else:
                   print(f"Input must be within 0-100%.")
       else:
           running = False

   average = average_of_marks(list)

   # output
   print(f"\nThe average mark is: {average:.2f}%.")

   print("\nDone.")


if __name__ == "__main__":
   main()



