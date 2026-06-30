import cv2 as cv
import numpy as np

# asking the user to type any random sentence or text
user_string = input("Enter any text string sequence: ")

# a list of all the letters we want to search for
vowels = "AEIOUaeiou"

# looping through the typed text and picking out only the vowels
found_vowels = [char for char in user_string if char in vowels]

# printing the list of vowels we found
print(f"Extracted Vowels: {found_vowels}")

# printing how many vowels we found in total
print(f"Total Vowel Count: {len(found_vowels)}")