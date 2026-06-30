import cv2 as cv
import numpy as np

fleet = { 
    "PX4_001": {"battery": 87, "altitude": 120, "status": "active", "payload_kg": 1.2}, 
    "PX4_002": {"battery": 23, "altitude": 0, "status": "grounded", "payload_kg": 0}, 
    "PX4_003": {"battery": 56, "altitude": 85, "status": "active", "payload_kg": 0.8}, 
    "PX4_004": {"battery": 11, "altitude": 30, "status": "returning", "payload_kg": 0.5}, 
} 
fleet["PX4_005"]= {"battery": 95, "altitiude":0, "status":"standby", "payload_kg": 0.0}
removed_drone = fleet.pop("PX4_002")

print(f"Details of removed drone: {removed_drone}")
for drone_id, details in fleet.items():
    
     if details["status"] == "active":
          print(f"{drone_id}: Battery: {details['battery']}%")

print(f"Final formatted fleet Summary: {fleet}")