import cv2
import matplotlib.pyplot as plt
import pytesseract
import os

# Path to Tesseract executable (adjust if installed elsewhere)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load the image
image_path = "sample-pan-card.jpg"   # change if your file is elsewhere
image = cv2.imread(image_path)

# Safety check
if image is None:
    raise FileNotFoundError(f"Image not found at {image_path}. Current directory: {os.getcwd()}")

# Convert BGR to RGB (for matplotlib display)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Gaussian blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Detect edges using Canny
edges = cv2.Canny(blur, 100, 200)

# --- Display results ---
plt.figure(figsize=(12, 6))

plt.subplot(1, 4, 1)
plt.imshow(image_rgb)
plt.title("Original")
plt.axis("off")

plt.subplot(1, 4, 2)
plt.imshow(gray, cmap='gray')
plt.title("Grayscale")
plt.axis("off")

plt.subplot(1, 4, 3)
plt.imshow(blur, cmap='gray')
plt.title("Blur")
plt.axis("off")

plt.subplot(1, 4, 4)
plt.imshow(edges, cmap='gray')
plt.title("Edges")
plt.axis("off")

plt.tight_layout()
plt.show()

# --- OCR with Tesseract ---
text = pytesseract.image_to_string(gray)
print("Extracted Text:")
print(text)
