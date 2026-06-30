import cv2 as cv
import numpy as np

# turning on the main computer webcam to get live video
cap = cv.VideoCapture(0)

# starting a loop that runs forever until we stop it
while True:
    # reading one single snapshot frame from the live camera
    ret, frame = cap.read()
    # if the camera breaks or stops leave the loop
    if not ret:
        break
        
    # changing the frame colors to hsv mode so finding red is easier
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    
    # setting the low and high numbers for dark red shades
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    # setting the low and high numbers for bright pinkish red shades
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])
    
    # finding all pixels that fit in the first red range
    mask1 = cv.inRange(hsv, lower_red1, upper_red1)
    # finding all pixels that fit in the second red range
    mask2 = cv.inRange(hsv, lower_red2, upper_red2)
    # joining both red masks together into one master mask
    mask = mask1 + mask2
    
    # finding outlines of the red shapes from our mask
    contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    
    # if we found at least one red shape outline
    if len(contours) > 0:
        # picking out the biggest red shape from the list
        largest_contour = max(contours, key=cv.contourArea)
        # finding the middle point and size to fit a circle around it
        (x, y), radius = cv.minEnclosingCircle(largest_contour)
        
        # if the red object is big enough and not just small screen noise
        if radius > 10:
            # drawing a green circle around the red object on the screen
            cv.circle(frame, (int(x), int(y)), int(radius), (0, 255, 0), 2)
            # writing green text on the screen saying it found it
            cv.putText(frame, "Object Detected", (50, 50), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    # if no red shape is anywhere on the screen
    else:
        # writing red text saying the object is missing
        cv.putText(frame, "Object Lost")