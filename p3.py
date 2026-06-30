import cv2 as cv
import numpy as np

#given information
max_takeoff_weight = 4.5
frame_weight = 1.2
battery_weight = 0.8
num_propellers = 4
motor_weight = 0.075
is_gps_enabled = True
gps_module_weight = 0.05

#Compute total motor weight by multiplying the weight per motor by the total number of motor
total_motor_weight = motor_weight * num_propellers

max_payload = max_takeoff_weight - frame_weight - battery_weight - total_motor_weight - gps_module_weight

print(f"Maximum payload : {max_payload} kg")

print("Types of data of each variable:", type(max_takeoff_weight), type(frame_weight), type(battery_weight), type(num_propellers), type(motor_weight), type(is_gps_enabled), type(gps_module_weight))

camera_fits = max_payload >= 1.8
print(f"Payload is enought to carry a 1.8 kg camera: {camera_fits}")
    
max_takeoff_grams = int(max_takeoff_weight * 1000)
print(f"Max Takeoff Weight in grams: {max_takeoff_grams}")