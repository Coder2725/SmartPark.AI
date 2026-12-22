import cv2
import numpy as np

img = cv2.imread("dark.jpg")
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.namedWindow("img", cv2.WINDOW_NORMAL)
cv2.resizeWindow("img", 600, 600)

cv2.namedWindow("img2", cv2.WINDOW_NORMAL)

img2 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 115, 1)
cv2.resizeWindow("img2", 600, 600)

cv2.imshow ("img", img)
cv2.imshow ("img2", img2)

cv2.waitKey(0)
cv2.destroyAllWindows()