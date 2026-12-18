import cv2
import numpy as np

img = cv2.imread('download.jpg')

if img is None:
    print("Image not found")
else:
    cv2.imshow("myimage", img)
    cv2.waitKey(0)          
    cv2.destroyAllWindows()     
print("cv3.imread")