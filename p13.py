import cv2 as cv
import numpy as np

# asking the user to type where the drone starts
coords_input = input("Enter starting x and y coordinates separated by a comma (e.g., 5,3): ")

# cutting the typed text at the comma to separate x and y
x_str, y_str = coords_input.split(",")

# changing the typed text into real numbers and cleaning up extra spaces
x = int(x_str.strip())
y = int(y_str.strip())

# asking the user which way to move
direction = input("Enter movement orientation direction (horizontal or vertical): ").strip().lower()

# asking the user how many steps to take
steps = int(input("Enter total number of grid coordinate steps to move: "))

# a loop that runs for every step the user wanted
for i in range(steps):
    # if moving sideways add 1 to the x number
    if direction == "horizontal":
        x += 1
    # if moving up or down add 1 to the y number
    elif direction == "vertical":
        y += 1
    # print the new position after each step
    print(f"({x},{y})")