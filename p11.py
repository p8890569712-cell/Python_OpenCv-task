import cv2 as cv
import numpy as np
# a list of map points where the drone needs to go
waypoints = [(0,0), (3,4), (6,8), (10,8), (10,0)]
# a function that calls itself to find the total distance of the flight
def total_distance(waypoints, index=0):
    # if we reach the last point stop the function
    if index >= len(waypoints) - 1:
        return 0.0
 
    # getting the x and y numbers for the current point and the next point
    x1, y1 = waypoints[index]
    x2, y2 = waypoints[index + 1]
    
    # doing math to find the straight line distance between these two points
    leg_dist = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
    
    # adding this distance to the next distance check
    return leg_dist + total_distance(waypoints, index + 1)
# a function that calls itself to find the single longest jump
def find_longest_leg(waypoints, index=0, max_dist=0):
    # if we reach the end of the points return the biggest number we found
    if index >= len(waypoints) - 1:
        return max_dist
  
    # getting the x and y coordinates for this point and the next point
    x1, y1 = waypoints[index]
    x2, y2 = waypoints[index + 1]
    
    # math to find the distance between these two points
    leg_dist = ((x2 - x1)**2 + (y2 - y1)**2)**0.5

    # if this distance is bigger than our old biggest distance save it
    if leg_dist > max_dist:
        max_dist = leg_dist

    # run the function again for the next points with our biggest distance
    return find_longest_leg(waypoints, index + 1, max_dist)
# printing the final calculations
print(f"Total Path Distance: {total_distance(waypoints)}")
print(f"Longest Single Leg: {find_longest_leg(waypoints)}")