import cv2

img = cv2.imread("flower.webp")
cv2.imshow("Orignal Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("flower_copy.webp", img)

img = cv2.imread("flower.webp", 0)
cv2.imshow("Flower in Black and White", img)
cv2.waitKey(5000)
cv2.destroyAllWindows()