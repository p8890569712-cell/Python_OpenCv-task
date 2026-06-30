import cv2 as cv
import numpy as np
#taking input from the user
a = int(input("Enter your option : 1 for Roll, 2 for Pitch or 3 for Yaw :"))

#checking isf user chose option 1
if a == 1 :
    print("Slow down left motors for left roll or right motors for right roll")

#checking if user chose option 2
elif a == 2 :
    print("Speed up rear motors for Forward pitch or Slow down for Backward pitch")

#checking if user chose option 3
elif a == 3 :
    print("Speed up CCW motors for Yaw right or speed up CW motors for Yaw left")

#checking otherwise
else :
    print("INVALID CHOICE!!")