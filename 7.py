import cv2

cap = cv2.VideoCapture("video.mov")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow("Video", frame)
    if cv2.waitKey(1) == 27:   # Slow motion
        break
