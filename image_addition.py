import cv2

image1 = cv2.imread("lhama1.jpg")
image2 = cv2.imread("manatee.jpg")

weighted_sum = cv2.addWeighted(image1,0.5,image2,0.5,0)
weighted_sum_2 = cv2.addWeighted(image1,0.2,image2,0.8,0)
weighted_sum_3 = cv2.addWeighted(image1,0.8,image2,0.2,0)

cv2.imshow("image 1",image1)
cv2.waitKey(0)
cv2.imshow("image 2",image2)
cv2.waitKey(0)
cv2.imshow("added_image",weighted_sum)
cv2.waitKey(0)
cv2.imshow("added_image_2",weighted_sum_2)
cv2.waitKey(0)
cv2.imshow("added_image_3",weighted_sum_3)
cv2.waitKey(0)
cv2.destroyAllWindows()
