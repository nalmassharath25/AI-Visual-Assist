import cv2
from ultralytics import YOLO

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

print("🎥 LIVE DETECTION STARTED! Press Q to quit")
while True:
    ret, frame = cap.read()
    if ret:
        # Speed optimization
        small = cv2.resize(frame, (640,480))
        results = model(small, conf=0.5, verbose=False)
        
        # Draw ALL 80 objects
        for r in results:
            if r.boxes is not None:
                for box in r.boxes:
                    x1,y1,x2,y2 = box.xyxy[0].cpu().numpy()
                    conf = box.conf[0]
                    label = model.names[int(box.cls[0])]
                    
                    # Green box + label
                    cv2.rectangle(frame, (int(x1),int(y1)), (int(x2),int(y2)), (0,255,0), 2)
                    cv2.putText(frame, f'{label} {conf:.1f}', (int(x1),int(y1)-10),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
        
        cv2.imshow('STEP 3 - LIVE OBJECT DETECTION', frame)
    
    if cv2.waitKey(1) == ord('q'): break

cap.release(); cv2.destroyAllWindows()
print("✅ LIVE DETECTION PERFECT!")