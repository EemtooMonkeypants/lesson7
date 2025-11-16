import cv2
import numpy as np
import time
# print(cv2.__version__)
rawvideo = cv2.VideoCapture('video.mp4')
time.sleep(1)
count = 0
bg = 0
for i in range(60):
    return_val,bg=rawvideo.read()
    if return_val==False:
        continue
bg = np.flip(bg,axis=1)
while(rawvideo.isOpened()):
    return_val,img = rawvideo.read()
    if not return_val:
        break
    