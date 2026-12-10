# B letter (pixabay-1350096) has garbage colours in its transparent holes: keep the letter, black everywhere else
import cv2, numpy as np, sys
img = cv2.imread(sys.argv[1]); h = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
letter = cv2.inRange(h, (10, 30, 30), (40, 150, 200)) | cv2.inRange(h, (5, 100, 120), (24, 255, 255))   # wood (low sat) + copper rim (bright)
letter = cv2.morphologyEx(letter, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
letter = cv2.morphologyEx(letter, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
cs, hier = cv2.findContours(letter, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
outer = max(range(len(cs)), key=lambda i: cv2.contourArea(cs[i]))
m = np.zeros(letter.shape, np.uint8); cv2.drawContours(m, cs, outer, 255, -1)
for i in range(len(cs)):                                       # holes of the letter (children of the outer contour)
    if hier[0][i][3] == outer and cv2.contourArea(cs[i]) > 2000:
        cv2.drawContours(m, cs, i, 0, -1)
img[m == 0] = 0
cv2.imwrite(sys.argv[2], img)
