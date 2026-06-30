import cv2 as cv
import numpy as np

# asking the user to type one small letter
user_char = input("Enter a single lowercase letter (a-z): ")

# getting the secret computer number for that small letter
lowercase_ascii = ord(user_char)

# subtracting 32 from the number to get the uppercase version number
uppercase_ascii = lowercase_ascii - 32

# turning the new number back into a normal big letter
uppercase_char = chr(uppercase_ascii)

# printing the big letter on the screen
print(f"Uppercase Output: {uppercase_char}")