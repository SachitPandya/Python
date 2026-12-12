"""Print a sharpness score for an image (variance of the Laplacian).
Lower = blurrier. Usage: python blur_detection.py path/to/image.jpg
"""
import sys
import cv2

img_path = sys.argv[1] if len(sys.argv) > 1 else "../data/images/balloons_noisy.png"
img = cv2.imread(img_path)
if img is None:
    sys.exit(f"Could not read image: {img_path}")

img=cv2.resize(img,(128,128))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.equalizeHist(gray)                           # normalize brightness/contrast
print( cv2.Laplacian(gray, cv2.CV_64F).var())
