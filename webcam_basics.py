import cv2

cap = cv2.VideoCapture(0)

## basic trial ##
# print(cap.isOpened())
# ret, frame = cap.read()
# if ret:
#     cv2.imshow("My first image", frame)
#     cv2.waitKey(0)
# cap.release()
# cv2.destroyAllWindows()

while True:
    ret, frame = cap.read()
    if ret:
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        cv2.imshow("BGR webcam", frame)
        cv2.imshow("RGB webcam", rgb)
        key = cv2.waitKey(1)
        if key == ord('q'):
            break
    else:
        break
cap.release()
cv2.destroyAllWindows()