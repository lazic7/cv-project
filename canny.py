import cv2
import os

img = cv2.imread("images/elipse_coins.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur_weak   = cv2.GaussianBlur(gray, (5, 5), 0)
blur_med    = cv2.GaussianBlur(gray, (9, 9), 0)
blur_strong = cv2.GaussianBlur(gray, (21, 21), 0)

# Canny (isti pragovi, različit blur)
canny_gray  = cv2.Canny(gray, 100, 200)
canny_weak  = cv2.Canny(blur_weak, 100, 200)
canny_med   = cv2.Canny(blur_med, 100, 200)
canny_strong= cv2.Canny(blur_strong, 100, 200)

cv2.imwrite("rezultati_canny/05_canny_gray_elipse.png", canny_gray)
cv2.imwrite("rezultati_canny/06_canny_blur_weak_elipse.png", canny_weak)
cv2.imwrite("rezultati_canny/07_canny_blur_med_elipse.png", canny_med)
cv2.imwrite("rezultati_canny/08_canny_blur_strong_elipse.png", canny_strong)

cv2.imshow("Canny - no blur", canny_gray)
cv2.imshow("Canny - blur weak", canny_weak)
cv2.imshow("Canny - blur medium", canny_med)
cv2.imshow("Canny - blur strong", canny_strong)

cv2.waitKey(0)
cv2.destroyAllWindows()
