import cv2
import numpy as np
import os

IMAGE_PATH = "images/connected_coins.jpg"
OUTPUT_DIR = "results/connected_coins"
SHOW_WINDOWS = False

PARAM1 = 100
PARAM2 = 60
MIN_RADIUS = 95
MAX_RADIUS = 150
MIN_DIST = 145
BLUR_SIZE = 9

os.makedirs(OUTPUT_DIR, exist_ok=True)

img = cv2.imread(IMAGE_PATH)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

gray = cv2.GaussianBlur(gray, (BLUR_SIZE, BLUR_SIZE), 0)

canny = cv2.Canny(gray, 100, 200)

cv2.imwrite(os.path.join(OUTPUT_DIR, "01_gray_blur_9x9.png"), gray)
cv2.imwrite(os.path.join(OUTPUT_DIR, "02_canny_100_200.png"), canny)

if SHOW_WINDOWS:
    cv2.imshow("Gray", gray)
    cv2.imshow("Canny", canny)

circles = cv2.HoughCircles(
    gray,
    cv2.HOUGH_GRADIENT,
    dp=1.2,
    minDist=MIN_DIST,
    param1=PARAM1,
    param2=PARAM2,
    minRadius=MIN_RADIUS,
    maxRadius=MAX_RADIUS
)

if circles is not None:
    circles = np.uint16(np.around(circles))
    for x,y,r in circles[0, :]:
        cv2.circle(img, (x, y), r, (0, 255, 0), 2)
        cv2.circle(img, (x, y), 2, (0, 0, 255), 3)

    detected_count = len(circles[0])
    print(f"Detected {detected_count} coins.")
    print(f"Circles (x, y, r): {circles[0].tolist()}")
else:
    detected_count = 0
    print("Detected 0 coins.")

cv2.imwrite(os.path.join(OUTPUT_DIR, "03_detected_circles.jpg"), img)

with open(os.path.join(OUTPUT_DIR, "parameters.txt"), "w", encoding="utf-8") as file:
    file.write(f"image={IMAGE_PATH}\n")
    file.write(f"blur=GaussianBlur {BLUR_SIZE}x{BLUR_SIZE}\n")
    file.write("canny=100,200\n")
    file.write("method=cv2.HOUGH_GRADIENT\n")
    file.write("dp=1.2\n")
    file.write(f"minDist={MIN_DIST}\n")
    file.write(f"param1={PARAM1}\n")
    file.write(f"param2={PARAM2}\n")
    file.write(f"minRadius={MIN_RADIUS}\n")
    file.write(f"maxRadius={MAX_RADIUS}\n")
    file.write(f"detected_count={detected_count}\n")

if SHOW_WINDOWS:
    cv2.imshow('Detected Coins', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
