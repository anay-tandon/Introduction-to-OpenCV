import cv2

img = cv2.imread("pikachu.png")

cv2.imshow("My Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

#gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

img = cv2.imread("pikachu.png", 0)
cv2.imshow("Pikachu in Black and White", img)
cv2.imwrite("pikachuBlackwhite.png", img)
cv2.waitKey(delay = 5000)
cv2.destroyAllWindows()

