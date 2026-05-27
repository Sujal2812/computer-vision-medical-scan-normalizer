import cv2

img = cv2.imread("../dataset/fruits.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert to HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Save
cv2.imwrite("../output/grayscale.jpg", gray)
cv2.imwrite("../output/hsv.jpg", hsv)

# Show
cv2.imshow("Original", img)
cv2.imshow("Grayscale", gray)
cv2.imshow("HSV", hsv)

cv2.waitKey(0)
cv2.destroyAllWindows()