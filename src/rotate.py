import cv2
import numpy as np

img = cv2.imread("../dataset/lena.jpg")

(h, w) = img.shape[:2]

center = (w // 2, h // 2)

# 45 degree rotation matrix
matrix_45 = cv2.getRotationMatrix2D(center, 45, 1.0)

cos = np.abs(matrix_45[0, 0])
sin = np.abs(matrix_45[0, 1])

new_w = int((h * sin) + (w * cos))
new_h = int((h * cos) + (w * sin))

matrix_45[0, 2] += (new_w / 2) - center[0]
matrix_45[1, 2] += (new_h / 2) - center[1]

rotated_45 = cv2.warpAffine(img, matrix_45, (new_w, new_h))

# 90 degree rotation
matrix_90 = cv2.getRotationMatrix2D(center, 90, 1.0)

rotated_90 = cv2.warpAffine(img, matrix_90, (w, h))

# Save
cv2.imwrite("../output/rotated_45.jpg", rotated_45)
cv2.imwrite("../output/rotated_90.jpg", rotated_90)

# Show
cv2.imshow("45 Degree", rotated_45)
cv2.imshow("90 Degree", rotated_90)

cv2.waitKey(0)
cv2.destroyAllWindows()