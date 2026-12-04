# cafe_inventory
Cafe Inventory Assistant ========================  What the program does --------------------- The program checks the stock of 10 cafe ingredients. It estimates how many days each ingredient will last. It shows the stock status, suggested order quantity, and reason.

Requirements
------------
Python 3
No extra libraries are required.

How to run
----------
1. Open a terminal in the folder containing cafe_inventory.py.
2. Run:

   python cafe_inventory.py

3. For each ingredient, enter:
   - Current stock
   - Average daily use

Use the same unit for both numbers, such as litres or kilograms.

Decision rules
--------------
URGENT: stock will last one day or less.
REORDER SOON: stock will last more than one day and up to three days.
ENOUGH STOCK: stock will last more than three days.

The suggested order quantity aims to bring stock up to three days
of average use.

Input rules
-----------
- Current stock must be zero or a positive number.
- Average daily use must be greater than zero.
- If text or an invalid number is entered, the program asks again.

Files
-----
cafe_inventory.py   The Python program
README.txt           This file
