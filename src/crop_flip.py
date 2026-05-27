import cv2

img = cv2.imread("../dataset/lena.jpg")

# ROI Crop
crop = img[100:300, 100:300]

# Horizontal Flip
horizontal = cv2.flip(crop, 1)

# Vertical Flip
vertical = cv2.flip(crop, 0)

# Save
cv2.imwrite("../output/crop.jpg", crop)
cv2.imwrite("../output/horizontal.jpg", horizontal)
cv2.imwrite("../output/vertical.jpg", vertical)

# Show
cv2.imshow("Original Crop", crop)
cv2.imshow("Horizontal Flip", horizontal)
cv2.imshow("Vertical Flip", vertical)

cv2.waitKey(0)
cv2.destroyAllWindows()