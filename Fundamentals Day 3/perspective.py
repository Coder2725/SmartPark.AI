import cv2 
import numpy as np

width, height = 500, 600
img = cv2.imread("perspective.jpg")
img = cv2.resize(img, (600, 600))

points = np.float32([[136, 389], [241, 292], [314, 531], [409, 399]])
points1 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])

perp = cv2.getPerspectiveTransform(points, points1)
img2 = cv2.warpPerspective(img, perp, (width, height))
cv2.imshow("Original Image", img)
cv2.imshow("Cropped Image", img2)

cv2.waitKey(0)
cv2.destroyAllWindows()