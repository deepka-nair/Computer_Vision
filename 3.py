import cv2
img=cv2.imread("img.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
edges=cv2.Canny(gray,100,200)
cv2.imshow("original",img)
cv2.imshow("canny edge img",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()