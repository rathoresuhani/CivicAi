from ultralytics import YOLO
from transformers import pipeline

# Load YOLO model for object detection
yolo_model = YOLO("yolov8n.pt")  # lightweight model

# Optional: Text classification for issue type
issue_classifier = pipeline("text-classification", model="bhadresh-savani/bert-base-uncased-emotion")

def detect_objects(image_path: str):
    results = yolo_model(image_path)
    return results[0].boxes  # bounding boxes, labels, confidence

def classify_issue(text: str):
    result = issue_classifier(text)
    return result[0]["label"]

