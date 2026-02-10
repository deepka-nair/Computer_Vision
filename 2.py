import cv2
img=cv2.imread("img.png")
blur=cv2.GaussianBlur(img,(7,7),0)
cv2.imshow("original",img)
cv2.imshow("gaussian blurred image",blur)
cv2.waitKey(0)
cv2.destroyAllWindows()