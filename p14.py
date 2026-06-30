import cv2 as cv
import numpy as np

# the right username and password stored in the computer
correct_user = "open_cv"
correct_pass = "userpass_123"

# asking the user to type their username and password
input_user = input("Enter your unique User ID string: ")
input_pass = input("Enter your secure account password: ")

# checking if the typed text matches the right text ignoring big letters
if input_user.lower() == correct_user and input_pass.lower() == correct_pass:
    print("Drone connected successfully")
else:
    print("Authentication failed: Incorrect User ID or password")
    