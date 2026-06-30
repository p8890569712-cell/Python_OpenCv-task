import cv2 as cv
import numpy as np

body = float(input("Enter Drone's body weight (in kg):") )
payload = float(input("Enter Payload weight (in kg):"))

#summing up total weight
output = body + payload

print(f"Total weight is: {output} kg")

#checking weightcap for the total weight
if output > 2.0 :
    print("Total weight id greater than 2kg")

else:
    print("Total weight is less than or equal to 2 kg")
