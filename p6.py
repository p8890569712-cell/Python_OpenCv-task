import cv2 as cv
import numpy as np
# tuple holding fixed waypoint data that cannot change
waypoints = (
    ("WP1", 23.0225, 72.5714, 50),
    ("WP2", 23.0312, 72.5801, 80),
    ("WP3", 23.0401, 72.5900, 100),
    ("WP4", 23.0225, 72.5714, 0),
)
# printing how many waypoints there are in total
print(f"Total number of waypoints: {len(waypoints)}")

# looping through each waypoint to print details clearly
for name, lattitude, longitude, altitude in waypoints:
     print(f"Waypoint: {name} -> Lat: {lattitude}, Lon: {longitude}, Alt: {altitude}m")

# setting the first waypoint as a starting point to find the highest one
highest_wp = waypoints[0]

# looping through waypoints to find the one with the biggest altitude
for wp in waypoints:
     if wp[3] > highest_wp[3]:
           highest_wp = wp

# printing the name and height of the highest waypoint found
print(f"Highest Waypoint: {highest_wp[0]} at {highest_wp[3]}m")

# checking if this specific waypoint is inside our data list
exists = ("WP2", 23.0312, 72.5801, 80) in waypoints

# printing true or false if it exists
print(f"WP2 Exists: {exists}")

# trying to change the altitude of the first waypoint
try:
    waypoints[0][3] = 60
# catching the error because tuples cannot be modified after creation
except TypeError:
     print("Waypoint data is immutable\nmission integrity protected!")