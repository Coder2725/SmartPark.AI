import cv2
import numpy as np

img = cv2.imread("img1.jpg")
X1 = 0 
Y1 = 0
flag = False
tempImg = img

def shape (event, x, y, forms, params):
    global X1, Y1, X2, Y2, X3, Y3, flag, tempImg

    if event == 1:
        flag = True
        X1 = x
        Y1 = y
        tempImg = img
    elif event == 0 and flag == True:
        nImg = img.copy()
        cv2.rectangle(nImg, (X1, Y1), (x, y), color = (0, 0, 255), thickness = 2)
        tempImg = nImg
    elif event == 4:
        flag = False
        cv2.rectangle(img, (X1, Y1), (x, y), color = (255, 0, 0), thickness = 4)
        cv2.imwrite("croppedButterfly.jpg", img[Y1:y, X1:x, :])

   


cv2.namedWindow(winname='Butterfly')
cv2.setMouseCallback('Butterfly', shape)

while True:
    cv2.imshow ('Butterfly', tempImg)

    if cv2.waitKey(1) & 0xFF == ord('x'):
        break