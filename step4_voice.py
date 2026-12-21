import cv2, pyttsx3
from ultralytics import YOLO
import time

# Voice setup (OFFLINE)
engine = pyttsx3.init()
engine.setProperty('rate', 160)
print("🔊 VOICE READY!")

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

print("🎤 VOICE DETECTION! Q=Quit")
while True:
    ret, frame = cap.read()
    if ret:
        small = cv2.resize(frame, (640,480))
        results = model(small, conf=0.5, verbose=False)
        
        # Voice objects
        voice_list = []
        for r in results:
            if r.boxes is not None:
                for box in r.boxes:
                    x1,y1,x2,y2 = box.xyxy[0].cpu().numpy()
                    label = model.names[int(box.cls[0])]
                    
                    # Draw box
                    cv2.rectangle(frame, (int(x1),int(y1)), (int(x2),int(y2)), (0,255,0), 2)
                    cv2.putText(frame, label, (int(x1),int(y1)-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
                    
                    # Voice text
                    if label == 'person': voice_list.append("Person nearby")
                    else: voice_list.append(f"{label.title()} ahead")
        
        # Speak (repeats fast - fixed next)
        for text in set(voice_list):
            engine.say(text); engine.runAndWait()
        
        cv2.imshow('STEP 4 - VOICE DETECTION', frame)
    
    if cv2.waitKey(1) == ord('q'): break

cap.release(); cv2.destroyAllWindows()