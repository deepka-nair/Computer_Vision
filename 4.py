import cv2

img = cv2.imread("img.png", 0)   # grayscale
equal = cv2.equalizeHist(img)

cv2.imshow("Original", img)
cv2.imshow("Equalized", equal)
cv2.waitKey(0)
cv2.destroyAllWindows()