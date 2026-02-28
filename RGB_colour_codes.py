import cv2
import numpy as np

image1 = cv2.imread("cat_1.jpg")
#This will split the image into three colours, blue, green and red
b,g,r = cv2.split(image1)
#This will generate a blank channel for the colour codes(contains 0)
blank = np.zeros_like(b)
blue_image = cv2.merge([b,blank,blank])
green_image = cv2.merge([blank,g,blank])
red_image = cv2.merge([blank,blank,r])


cv2.imshow("original image",image1)
cv2.imshow("Blue colour image",blue_image)
cv2.imshow("Green colour image",green_image)
cv2.imshow("Red colour image",red_image)
cv2.waitKey(0)
cv2.destroyAllWindows()



