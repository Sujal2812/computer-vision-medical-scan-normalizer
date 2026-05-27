import cv2
import os

input_folder = "../dataset"
output_folder = "../output"

# Standard size
SIZE = (256, 256)

# Read all images
for filename in os.listdir(input_folder):

    image_path = os.path.join(input_folder, filename)

    img = cv2.imread(image_path)

    if img is None:
        continue

    # Resize image
    resized = cv2.resize(
        img,
        SIZE,
        interpolation=cv2.INTER_AREA
    )

    # Convert to grayscale
    gray = cv2.cvtColor(
        resized,
        cv2.COLOR_BGR2GRAY
    )

    # Output path
    output_path = os.path.join(
        output_folder,
        f"normalized_{filename}"
    )

    # Save image
    cv2.imwrite(output_path, gray)

    print(f"Processed: {filename}")

print("\nNormalization Completed.")