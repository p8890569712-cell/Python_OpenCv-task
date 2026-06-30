import cv2 as cv
import numpy as np
# drone data string coming from the drone
telemetry = "DRONE_ID:PX4_001|ALT:120.5m|SPEED:18.3kmph BATT:67% STATUS:HOVERING|GPS:23.0225N,72.5714E"

# cutting the string into pieces using the | character
parts = telemetry.split("|")

# getting the drone id by slicing the first piece
drone_id = parts[0][9:]

# getting the altitude number and changing it to a float decimal
altitude = float(parts[1][4:-1])

# splitting the third piece by spaces to get speed, battery, and status
sub_parts = parts[2].split(" ")

# getting the speed number and making it a float decimal
speed = float(sub_parts[0][6:-4])

# getting the battery number and making it an integer
battery = int(sub_parts[1][5:-1])

# getting the status text
status = sub_parts[2][7:]

# getting the gps coordinates text from the last piece
gps_coords = parts[3][4:]

# checking if the word hover is inside the status text
is_hovering = "HOVER" in status.upper()

# printing if the drone is hovering or not
print(f"Is Hovering: {is_hovering}")

# printing the neat summary of the drone data
print(f"[{drone_id}] Altitude: {altitude}m | Battery: {battery}% | Coords: {gps_coords}")