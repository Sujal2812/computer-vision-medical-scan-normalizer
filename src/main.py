import cv2
import os

# Dataset folder path
dataset_path = "../dataset"

# Image names
images = [
    "lena.jpg",
    "baboon.jpg",
    "fruits.jpg",
    "smarties.png",
    "sudoku.png"
]

print("\n===== IMAGE SHAPE VALIDATION =====\n")

for image_name in images:

    image_path = os.path.join(dataset_path, image_name)

    img = cv2.imread(image_path)

    if img is not None:

        height, width, channels = img.shape

        print(f"Image: {image_name}")
        print(f"Height = {height}")
        print(f"Width = {width}")
        print(f"Channels = {channels}")
        print("-" * 40)

    else:
        print(f"Could not load {image_name}")