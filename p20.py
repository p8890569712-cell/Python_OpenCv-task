import cv2 as cv
import numpy as np
import os

# Get the directory where p20.py is located
script_dir = os.path.dirname(os.path.abspath(__file__))
# Combine it with the filename
image_path = os.path.join(script_dir, "sample.jpg")

img = cv.imread(image_path)
img = cv.imread("sample.jpg")  # Load the image
base_img = img.copy()  # Make a clean backup copy


# This function runs whenever the mouse interacts with the window
def mouse_callback(event, x, y, flags, param):
    global img
    if event == cv.EVENT_LBUTTONDOWN:
        h, w, _ = img.shape

        # Calculate column and row using float division to prevent truncation errors
        col = int(x / (w / 8))
        row = int(y / (h / 8))

        # Boundary protection: ensure clicks on the exact far edge stay within 0-7
        col = min(max(col, 0), 7)
        row = min(max(row, 0), 7)

        print(
            f"Grid Cell Clicked: Column {col}, Row {row} (Pixel X: {x}, Pixel Y: {y})"
        )

        # Reset the image to the clean backup version
        img = base_img.copy()

        # Calculate precise pixel boundaries for the selected cell
        x1 = int(col * (w / 8))
        y1 = int(row * (h / 8))
        x2 = int((col + 1) * (w / 8))
        y2 = int((row + 1) * (h / 8))

        # Draw a solid blue rectangle over the clicked cell
        cv.rectangle(img, (x1, y1), (x2, y2), (255, 0, 0), -1)

        # Redraw the white grid lines over the new layout
        draw_grid()

        # Refresh the window
        cv.imshow("Aerial Grid View", img)


# This function draws a perfect 8x8 grid dynamically stretching to image borders
def draw_grid():
    h, w, _ = img.shape
    for i in range(1, 8):
        # Dynamic horizontal lines
        y_pos = int(i * (h / 8))
        cv.line(img, (0, y_pos), (w, y_pos), (255, 255, 255), 1)

        # Dynamic vertical lines
        x_pos = int(i * (w / 8))
        cv.line(img, (x_pos, 0), (x_pos, h), (255, 255, 255), 1)


# Initial setup and window execution
draw_grid()
cv.namedWindow("Aerial Grid View")
cv.setMouseCallback("Aerial Grid View", mouse_callback)
cv.imshow("Aerial Grid View", img)
cv.waitKey(0)
cv.destroyAllWindows()