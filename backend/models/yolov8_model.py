from ultralytics import YOLO

# Load YOLOv8 model (replace 'best.pt' with your trained weights)
model = YOLO("yolov8_best.pt")

def detect_issue(image_path: str) -> str:
    results = model(image_path)
    # Assume we take the top detection
    detected_class = results[0].boxes.cls[0].item()
    # Map class index to human-readable label
    class_map = {0: "pothole", 1: "garbage", 2: "streetlight"}
    return class_map.get(detected_class, "unknown")
