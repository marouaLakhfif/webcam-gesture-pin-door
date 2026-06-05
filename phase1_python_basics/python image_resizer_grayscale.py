import cv2
import os
input_path = os.path.join("Resources", "inputs", "images", "test.jpg")
output_path = os.path.join("Resources", "outputs", "images")
target_width = 640
target_height = 480
gray_output = os.path.join(output_path, "grayscale_output.jpg")
print(f"Output folder ready: {os.path.abspath(output_path)}")
img = cv2.imread(input_path)
if img is None :
    print(f"Error: Could not read the image from {input_path}. Please check the file path and ensure the image exists.")
    exit()
original_height, original_width = img.shape[:2]
print(f"Original dimensions: {original_width}x{original_height}")
resized = cv2.resize(img, (target_width, target_height))
print(f"Resized dimensions: {target_width} x {target_height}")
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
cv2.imwrite(gray_output, gray)
print(f"Grayscale image saved as {gray_output}")
cv2.imshow("Resized Image", resized)
cv2.imshow("Grayscale Image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()