# Assignment Name : Image as Numbers
# Description : Load an image, print shape, pixel values, channels, and explain them.
import numpy as np
from PIL import Image
# Load the image (replace with your image path)
image = Image.open('your_image.jpg')  # Example image path
# Convert the image to a NumPy array
image_array = np.array(image)       
# Print the shape of the image array
print(f"Image shape: {image_array.shape}")
# Print pixel values (for the first 5 pixels)
print("Pixel values for the first 5 pixels:")
print(image_array.reshape(-1, image_array.shape[2])[:5])  # Reshape to (num_pixels, num_channels) and print first 5
# Print the number of channels in the image
num_channels = image_array.shape[2] if len(image_array.shape) == 3 else 1
print(f"Number of channels: {num_channels}")    
# Explanation:
# An image is represented as a 3D array of pixel values, where the dimensions correspond to height, width, and color channels (e.g., RGB).
# Each pixel value is an integer between 0 and 255, representing the intensity of the color in that channel. For example, in an RGB image, a pixel with values (255, 0, 0) would be pure red, while (0, 255, 0) would be pure green.
# The number of channels indicates how many color components are present in the image. For instance, an RGB image has 3 channels (Red, Green, Blue), while a grayscale image has only 1 channel. Understanding the structure of the image data is crucial for tasks such as image processing and computer vision.       

