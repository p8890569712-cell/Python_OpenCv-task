import cv2 as cv
import numpy as np

# list of drone altitudes at different times
altitudes = [0, 15, 42, 78, 120, 118, 115, 50, 20, 0]

# finding the highest altitude in the list
max_alt = max(altitudes)

# finding the position or second when it hit highest altitude
max_index = altitudes.index(max_alt)

# printing the highest altitude and its time
print(f"Max Altitude: {max_alt}m at second {max_index}")

# calculating the average altitude of the whole flight
avg_alt = sum(altitudes) / len(altitudes)

# math loop to find how fast it climbed between each second
climb_rates = [altitudes[i+1] - altitudes[i] for i in range(len(altitudes)-1)]

# printing the list of climb speeds
print(f"Climb Rates: {climb_rates}")

# finding the fastest climb up speed
steepest_climb = max(climb_rates)

# finding the fastest drop down speed
steepest_descent = min(climb_rates)

# printing the fastest climb and descent values
print(f"Steepest Climb: {steepest_climb}m/s | Steepest Descent: {steepest_descent}m/s")

# making a new list that removes the zero values from the start and end
trimmed_path = [alt for alt in altitudes if alt != 0]

# printing the path without zeros
print(f"Trimmed Path: {trimmed_path}")