from ultralytics import YOLO

data_yaml = "animal_yolo.yaml"

model = YOLO("yolov8n.pt")  

model.train(
    data=data_yaml,
    epochs=50,
    imgsz=640,
    batch=8,         
    workers=4,      
    name="animal_yolo_run"   
)

print("Training launched. Check runs/detect/animal_yolo_run/weights for best.pt")
