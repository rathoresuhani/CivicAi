from models.model_handler import detect_objects

def analyze_issue(image_path: str):
    detections = detect_objects(image_path)
    issue_detected = None

    for obj in detections:
        cls = int(obj.cls[0])  # class index
        if cls in [3, 5, 7]:  # example class IDs (garbage, pothole, roadblock)
            issue_detected = "Garbage Dump" if cls == 3 else "Pothole" if cls == 5 else "Road Obstruction"
            break

    return issue_detected or "Unknown Issue"
