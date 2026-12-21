import cv2 
cap = cv2.VideoCapture(0)
if not cap.isOpened(): print("❌ CAMERA ERROR! Fix privacy settings"); exit()
print("✅ WEBCAM OK! Press Q to quit")
while True:
    ret, frame = cap.read()
    if ret: cv2.imshow('STEP 1 - CAMERA TEST', frame)
    if cv2.waitKey(1) == ord('q'): break
cap.release(); cv2.destroyAllWindows()