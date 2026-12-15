import os
import cv2
import cvzone
from cvzone.PoseModule import PoseDetector

shirtFolder = "Resources/Shirts"
shirtList = sorted(f for f in os.listdir(shirtFolder) if f.lower().endswith(".png"))


# Load all shirts once (not on every frame)
shirts = []
for name in shirtList:
    shirt = cv2.imread(os.path.join(shirtFolder, name), cv2.IMREAD_UNCHANGED)
    shirts.append(shirt)

widthRatio = 1.7    # shirt width / shoulder distance (bigger = wider shirt)
collarDrop = 0.18   # how far above the shoulders the shirt starts (fraction of height)
indexShirt = 0

cap = cv2.VideoCapture(0)
detector = PoseDetector()

while True:
    success, img = cap.read()
    if not success:
        break
    img = cv2.flip(img, 1)  # mirror view
    img = detector.findPose(img, draw=False)
    lmList, _ = detector.findPosition(img, draw=False)

    if lmList:
        x11, y11 = lmList[11][1:3]  # one shoulder (x, y)
        x12, y12 = lmList[12][1:3]  # other shoulder (x, y)
        width = int(abs(x12 - x11) * widthRatio)
        if width > 20:  # skip when you are sideways or too far away
            shirt = shirts[indexShirt]
            height = int(width * shirt.shape[0] / shirt.shape[1])
            resized = cv2.resize(shirt, (width, height), interpolation=cv2.INTER_AREA)
            x = (x11 + x12 - width) // 2
            y = int((y11 + y12) / 2 - height * collarDrop)
                        # trim the shirt so it never goes off screen
            frameH, frameW = img.shape[:2]
            visible = resized[max(-y, 0):max(frameH - y, 0), max(-x, 0):max(frameW - x, 0)]
            if visible.size:
                img = cvzone.overlayPNG(img, visible, [max(x, 0), max(y, 0)])

    cv2.imshow("Shirt Try On", img)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("a"):
        if indexShirt>0:
            indexShirt = indexShirt-1
    if key == ord("d"):
        if indexShirt<len(shirts)-1:
            indexShirt = indexShirt+1

cap.release()
cv2.destroyAllWindows()