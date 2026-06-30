import cv2 as cv
import numpy as np

# dictionary with current values of the drone for safety checks
drone_state = { 
    "battery": 18, 
    "altitude": 95, 
    "signal_strength": 40,  
    "distance_from_home": 850,
    "wind_speed": 38,        
    "obstacle_detected": True 
}

# a true/false switch to see if we need to fly home
rth_triggered = False

# checking if battery is lower than 20 percent
if drone_state["battery"] < 20:
    print("CRITICAL: RTH triggered - Low Battery")
    rth_triggered = True

# checking if connection signal is too weak
if drone_state["signal_strength"] < 30:
    print("WARNING: RTH triggered - Signal Lost")
    rth_triggered = True

# checking if the wind is blowing too fast
if drone_state["wind_speed"] > 35:
    print("WARNING: RTH triggered - High Wind")
    rth_triggered = True

# checking if something is blocking the path
if drone_state["obstacle_detected"] is True:
    print("CAUTION: Obstacle detected - Rerouting")
    rth_triggered = True

# if none of the bad things happened print that everything is okay
if not rth_triggered:
    print("All systems nominal")

# loop that runs until the drone lands and altitude reaches zero
while drone_state["altitude"] > 0:
    # lowering the altitude by 15 but not letting it go below zero
    drone_state["altitude"] = max(0, drone_state["altitude"] - 15)
    # lowering battery by 1 percent each step but not below zero
    drone_state["battery"] = max(0, drone_state["battery"] - 1)
    # printing the updates as the drone goes down
    print(f"Descent Progress -> Altitude: {drone_state['altitude']}m | Battery: {drone_state['battery']}%")