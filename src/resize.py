import cv2

img = cv2.imread("../dataset/lena.jpg")

# Resize using INTER_LINEAR
linear = cv2.resize(
    img,
    (800, 800),
    interpolation=cv2.INTER_LINEAR
)

# Resize using INTER_CUBIC
cubic = cv2.resize(
    img,
    (800, 800),
    interpolation=cv2.INTER_CUBIC
)

# Save outputs
cv2.imwrite("../output/linear.jpg", linear)
cv2.imwrite("../output/cubic.jpg", cubic)

# Show images
cv2.imshow("Original", img)
cv2.imshow("INTER_LINEAR", linear)
cv2.imshow("INTER_CUBIC", cubic)

cv2.waitKey(0)
cv2.destroyAllWindows()