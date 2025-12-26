import cv2
import time
from ultralytics import YOLO

# Load models ONCE
coco_model = YOLO("yolov8n.pt")
custom_model = YOLO("detect/animal_yolo_run3/weights/best.pt")

# Class lists
TRAINED_ANIMALS = ["Cheetah", "Jaguar", "Leopard", "Lion", "Tiger"]

COCO_ANIMALS = [
    "bird", "cat", "dog", "horse", "sheep",
    "cow", "elephant", "bear", "zebra", "giraffe"
]

DANGEROUS_ANIMALS = [
    "cheetah", "jaguar", "leopard",
    "lion", "tiger", "bear", "elephant"
]

# Alert control
last_detected_animal = None
last_alert_time = {}
ALERT_INTERVAL = 30  # seconds


def process_frame(frame):
    global last_detected_animal

    current_time = time.time()
    detected_animal = None
    detected_conf = 0
    detected_status = "SAFE"

    # -------- PRIORITY 1: CUSTOM MODEL --------
    custom_results = custom_model(frame, verbose=False)

    for r in custom_results:
        for box in r.boxes:
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            label = custom_model.names[cls]

            if conf < 0.7:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            cv2.rectangle(frame, (x1, y1), (x2, y2), (177, 156, 215), 2)
            cv2.putText(
                frame, f"{label} {conf:.2f}",
                (x1, y1 - 8),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                (177, 156, 215), 2
            )

            detected_animal = label
            detected_conf = conf
            detected_status = "🚨 DANGER" if label.lower() in DANGEROUS_ANIMALS else "✅ SAFE"

    # -------- PRIORITY 2: COCO MODEL --------
    if detected_animal is None:
        coco_results = coco_model(frame, verbose=False)

        for r in coco_results:
            for box in r.boxes:
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                label = coco_model.names[cls]

                if label.lower() not in COCO_ANIMALS or conf < 0.7:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), (192, 175, 226), 2)
                cv2.putText(
                    frame, f"{label} {conf:.2f}",
                    (x1, y1 - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (192, 175, 226), 2
                )

                detected_animal = label
                detected_conf = conf
                detected_status = "🚨 DANGER" if label.lower() in DANGEROUS_ANIMALS else "✅ SAFE"

    # -------- ALERT MEMORY LOGIC --------
    if detected_animal:
        last_time = last_alert_time.get(detected_animal, 0)

        if current_time - last_time > ALERT_INTERVAL:
            last_alert_time[detected_animal] = current_time
            last_detected_animal = {
                "animal": detected_animal,
                "confidence": round(detected_conf, 2),
                "status": detected_status
            }

    return frame


def get_alert():
    return last_detected_animal
