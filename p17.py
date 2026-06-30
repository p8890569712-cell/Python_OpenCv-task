import cv2 as cv
import numpy as np

# opening the drone photo file from the computer
img = cv.imread("drone_feed.jpg")

# changing the colored photo into a simple gray photo
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# turning gray parts into pure black or pure white to make it easy to read
_, thresh = cv.threshold(gray, 200, 255, cv.THRESH_BINARY)

# finding the outlines of all the shapes in the photo
contours, _ = cv.findContours(thresh, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

# looping through every shape outline found
for cnt in contours:
    # measuring the total length around the shape
    peri = cv.arcLength(cnt, True)
    # smoothing out the lines to easily count the corners
    approx = cv.approxPolyDP(cnt, 0.04 * peri, True)
    
    # if the shape has exactly 4 corners it must be our square pad
    if len(approx) == 4:
        # drawing a green line around the 4 corners
        cv.drawContours(img, [approx], -1, (0, 255, 0), 3)
        print("Landing pad detected! Initiating automated landing sequence...")
        # stop looking because we found the square
        break

# saving the drawn picture as a new file on the computer
cv.imwrite("sahi.jpg", img)