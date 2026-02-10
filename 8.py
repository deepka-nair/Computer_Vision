import cv2
import numpy as np

img = cv2.imread("img.png",0)
kernel = np.ones((5,5),np.uint8)
dilate = cv2.dilate(img, kernel, 1)

cv2.imshow("Dilated", dilate)
cv2.waitKey(0)
