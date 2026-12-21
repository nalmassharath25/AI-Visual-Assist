from ultralytics import YOLO
import cv2; 
import numpy as np
print("STARTING...")

print("🔄 Downloading YOLOv8n (6MB, 1st time only)...")
model = YOLO('yolov8n.pt')  # **AUTO-DOWNLOADS**
print("✅ MODEL READY! Testing...")
print("MODEL LOADED")
# Sample image test
img = np.ones((480, 640, 3), dtype=np.uint8) * 255
cv2.rectangle(img, (150,150,250,350), (0,0,255), -1)  # Red person
cv2.rectangle(img, (350,250,450,350), (0,255,0), -1)  # Green chair

results = model(img, conf=0.3)
for r in results:
    for box in r.boxes:
        x1,y1,x2,y2 = box.xyxy[0].cpu().numpy()
        label = model.names[int(box.cls)]
        cv2.rectangle(img, (int(x1),int(y1)), (int(x2),int(y2)), (0,255,0), 2)
        cv2.putText(img, f'{label}', (int(x1),int(y1)-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

cv2.imwrite('DETECTION_TEST.jpg', img)
cv2.imshow('STEP 2 - YOLO TEST', img); cv2.waitKey(5000); cv2.destroyAllWindows()
print("✅ Check DETECTION_TEST.jpg - Green boxes = SUCCESS!")