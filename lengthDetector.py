import cv2
import numpy as np
import math

img = cv2.imread("resources/collection-of-basic-2d-shapes-for-kids-learning-colorful-geometric-shape-flash-cards-for-preschool-and-kindergarten-illustration-of-a-simple-2-dimensional-flat-shape-symbol-set-for-education-vector.jpg")
img = cv2.resize(img,(720, 500))
cv2.namedWindow("Image")
points = []
def findLength(points):
    x2 = points[1][0]   
    x1 = points[0][0]
    y2 = points[1][1]
    y1 = points[0][1]
    distance = math.sqrt(((x2-x1)/2)+((y2-y1)/2))
    print(distance)
def getPoints(event, x, y, param, flag):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        if len(points) <= 1:    
            points.append([x,y])
            cv2.circle(img,(x,y),1, (0,0,0), 20)
            cv2.circle(img,(x,y),1, (0,0,255), 5)
            if len(points) == 2:
                cv2.line(img, points[0], points[1],(0,255,0),2)
                findLength(points)
            cv2.imshow("Image", img)   

    # return distance

cv2.setMouseCallback("Image", getPoints)
cv2.imshow("Image", img)
cv2.waitKey(0)