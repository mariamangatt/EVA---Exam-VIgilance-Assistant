from ultralytics import YOLO
import cv2
import datetime

# Load YOLOv8 model
model = YOLO("models/yolov8n.pt")

# Log file
LOG_FILE = "logs/detections.log"

def log_detection(label, confidence):
    with open(LOG_FILE, "a") as f:
        time = datetime.datetime.now()
        f.write(f"{time} | {label} | {confidence:.2f}\n")

def start_detection():
    cap = cv2.VideoCapture(0)  # webcam

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                conf = float(box.conf[0])

                # Log only suspicious objects
                if label in ["cell phone", "book", "laptop"]:
                    log_detection(label, conf)

        cv2.imshow("Object Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_detection()
