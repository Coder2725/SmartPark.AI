import cv2 
import numpy as np
import time

vid = cv2.VideoCapture('http://192.168.1.42:8080/video')

done = False
pts = []
count = 0
width = 400
height = 650
pts1 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])

def selection_tool (event, x, y, flags, params):
    global pts, done, count

    if event == 1 and count < 4:
        pts.append([x, y])
        cv2.circle(img, (x, y), 5, color = (0, 0, 255), thickness = -1)
        count += 1
    elif count >= 4:
        pts = np.float32(pts)
        done = True
        
    cv2.imshow("Mark 4 corners of the parking bay", img)

def calliberate(img):
    whitePxls = cv2.countNonZero(img)
    return range(whitePxls-200, whitePxls+200)

streak = 0

def checkOccupied(img, thresh):
    global streak
    if cv2.countNonZero(img) not in thresh:
        streak += 1
        if streak >= 50:
            return True
    else: 
        streak = 0
        return False

firstFrame = True
last_state = None

cv2.namedWindow('Mark 4 corners of the parking bay')
cv2.setMouseCallback('Mark 4 corners of the parking bay', selection_tool)

while True:
    if done:
        cv2.destroyWindow('Mark 4 corners of the parking bay')

    ref, frame = vid.read()
    frame = cv2.resize(frame, (800, 450))

    if done:
        perp = cv2.getPerspectiveTransform(pts, pts1)
        wraped = cv2.warpPerspective(frame, perp, (width, height))
        img1 = cv2.cvtColor(wraped, cv2.COLOR_BGR2GRAY)
        img1 = cv2.adaptiveThreshold(img1, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 1)
        cv2.imshow("Trial", img1)
        if firstFrame:
            thresh = calliberate(img1)
            firstFrame = False
        filled = checkOccupied(img1, thresh)
        if filled != last_state and filled is not None:
            if filled:
                print('Occupied')
            else:
                print('Empty')
            last_state = filled
        cv2.destroyWindow('trial')


    cv2.imshow("Webcam", frame)
    if cv2.waitKey(1) & 0xFF == ord('p'):
        cv2.imwrite("selection.jpg", frame)
        img = cv2.imread('selection.jpg')
        cv2.imshow("Mark 4 corners of the parking bay", img)
    elif cv2.waitKey(1) & 0xFF == ord('x'):
        break

cv2.destroyAllWindows()