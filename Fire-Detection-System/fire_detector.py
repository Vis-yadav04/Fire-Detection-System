import cv2
from ultralytics import YOLO

class FireDetection:
    def __init__(self):
        self.model=YOLO("model/Trained-model.pt")

    def detectFire(self, frame):
        results = self.model(frame)
        return results[0].plot()
    
        
        