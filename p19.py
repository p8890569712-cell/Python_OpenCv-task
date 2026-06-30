import cv2 as cv
import numpy as np
img = cv.imread("sample.jpg")
base_img = img.copy()

def mouse_callback(event, x, y, flags, param):
    global img
    if event == cv.EVENT_LBUTTONDOWN:
        h, w, _ = img.shape
        cell_w, cell_h = w // 8, h // 8
        
        col = x // cell_w
        row = y // cell_h
        
        print(f"Grid Cell Clicked: Column {col}, Row {row} (Pixel X: {x}, Pixel Y: {y})")
        
        img = base_img.copy()
        x1, y1 = col * cell_w, row * cell_h
        x2, y2 = x1 + cell_w, y1 + cell_h
        
        cv.rectangle(img, (x1, y1), (x2, y2), (255, 0, 0), -1)
        draw_grid()
        cv.imshow("Aerial Grid View", img)

def draw_grid():
    h, w, _ = img.shape
    for i in range(1, 8):
        cv.line(img, (0, i * (h // 8)), (w, i * (h // 8)), (255, 255, 255), 1)
    for j in range(1, 8):
        cv.line(img, (j * (w // 8), 0), (j * (w // 8), h), (255, 255, 255), 1)

draw_grid()
cv.namedWindow("Aerial Grid View")
cv.setMouseCallback("Aerial Grid View", mouse_callback)
cv.imshow("Aerial Grid View", img)
cv.waitKey(0)
cv.destroyAllWindows()