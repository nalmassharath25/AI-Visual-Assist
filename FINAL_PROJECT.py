import cv2, pyttsx3, time, threading
from ultralytics import YOLO
from collections import defaultdict

class VisualAssistAI:
    def __init__(self):
        print("🚀 INITIALIZING AI VISUAL ASSIST...")
        self.model = YOLO('yolov8n.pt')
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 170)
        self.last_spoken = defaultdict(float)  # Smart no-repeat
        self.cooldown = 3.0  # 3 seconds per object
        self.frame_skip = 2  # Speed boost
        self.running = False
        
    def smart_speak(self, text):
        """Voice only if 3s passed"""
        now = time.time()
        if now - self.last_spoken[text] > self.cooldown:
            self.last_spoken[text] = now
            threading.Thread(target=self.engine.say, args=(text,), daemon=True).start()
            threading.Thread(target=self.engine.runAndWait, daemon=True).start()
    
    def run_detection(self):
        """Main detection loop - OPTIMIZED"""
        cap = cv2.VideoCapture(0)
        frame_count = 0
        
        print("✅ AI READY! Press SPACEBAR to START/STOP, Q=QUIT")
        print("Target objects: person, chair, bottle, table, car, bus, bike + 73 more!")
        
        while True:
            if cv2.waitKey(1) == ord('q'): break
            
            # Toggle start/stop
            key = cv2.waitKey(1) & 0xFF
            if key == ord(' '):  # Spacebar toggle
                self.running = not self.running
                status = "ON" if self.running else "OFF"
                print(f"🔄 Detection {status}!")
            
            ret, frame = cap.read()
            if not ret: continue
            
            if not self.running:
                cv2.imshow('🎯 AI VISUAL ASSISTANT - SPACE=START', frame)
                continue
            
            frame_count += 1
            if frame_count % self.frame_skip != 0:  # Skip frames = FASTER
                cv2.imshow('🎯 AI VISUAL ASSISTANT - SPACE=TOGGLE', frame)
                continue
            
            # DETECT (small image = fast)
            small = cv2.resize(frame, (416,416))
            results = self.model(small, conf=0.5, verbose=False)
            
            spoken = []
            for r in results:
                if r.boxes is not None:
                    for box in r.boxes:
                        x1,y1,x2,y2 = box.xyxy[0].cpu().numpy() * 1.5  # Scale back
                        label = self.model.names[int(box.cls[0])]
                        
                        # Draw PRO box
                        cv2.rectangle(frame, (int(x1),int(y1)), (int(x2),int(y2)), (0,255,0), 3)
                        cv2.putText(frame, f'{label}', (int(x1),int(y1)-20),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0), 2)
                        
                        # Smart voice (80 classes!)
                        text = "Person nearby" if label=='person' else f"{label.title()} ahead"
                        spoken.append(text)
            
            # Non-blocking smart voice
            for text in set(spoken):
                threading.Thread(target=self.smart_speak, args=(text,), daemon=True).start()
            
            cv2.imshow('🎯 AI VISUAL ASSISTANT - SPACE=TOGGLE', frame)
        
        cap.release(); cv2.destroyAllWindows()

# LAUNCH PROJECT
if __name__ == "__main__":
    ai = VisualAssistAI()
    ai.run_detection()