import numpy as np
import cv2

A = np.zeros((480,640,3), dtype=np.uint8)
A[100:300, 200:400] = (255,0,0)
# print(A.shape)
cv2.imshow("My first image", A)
cv2.waitKey(0)
cv2.destroyAllWindows()
