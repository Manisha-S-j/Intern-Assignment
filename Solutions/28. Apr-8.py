# Assignment Name : Image Filter Lab
# Description : Use OpenCV to grayscale, blur, detect edges and show before/after.
# import cv2  
# Load the image (replace with your image path) 
image = cv2.imread('your_image.jpg')  # Example image path
# Check if the image was loaded successfully
if image is None:
    print("Error: Image not found.")
else:
    # Grayscale the image
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Blur the image using Gaussian Blur
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)
    # Detect edges using Canny Edge Detection
    edges = cv2.Canny(blurred_image, 100, 200)
    # Display the original and processed images
    cv2.imshow('Original Image', image)
    cv2.imshow('Grayscale Image', gray_image)
    cv2.imshow('Blurred Image', blurred_image)
    cv2.imshow('Edge Detected Image', edges)
    # Wait until a key is pressed and close the windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
# Observations:
# 1. The original image is displayed in its full color, while the grayscale image shows the intensity of light in shades of gray, which can be useful for certain image processing tasks.
# 2. The blurred image reduces noise and detail, making it easier to detect edges in the next step. This is particularly helpful in images with a lot of texture or fine details.
# 3. The edge-detected image highlights the boundaries and edges within the image, which can be used for various applications such as object detection, image segmentation, and feature extraction. The Canny Edge Detection algorithm is effective in identifying strong edges while minimizing noise.     


