from flask import Flask, render_template, Response
import cv2
from ultralytics import YOLO

app = Flask(__name__)

# Load model once at startup
print("Loading YOLOv8 model...")
model = YOLO('yolov8n.pt')

def generate_frames():
    cap = cv2.VideoCapture(0)
    
    # Set camera resolution (optional)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    while True:
        success, frame = cap.read()
        if not success:
            break

        # Run tracking
        results = model.track(source=frame, persist=True, classes=0, verbose=False)
        annotated_frame = results[0].plot()

        # Count logic
        if results[0].boxes.id is not None:
             current_count = len(results[0].boxes.id)
             track_ids = results[0].boxes.id.int().cpu().tolist()
             message = f"People: {current_count} | IDs: {track_ids}"
        else:
             current_count = 0
             message = "People: 0"
        
        cv2.putText(annotated_frame, message, (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

        # Encode the frame in JPEG format
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame = buffer.tobytes()

        # Yield the frame in byte format
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
    
    cap.release()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    # Host 0.0.0.0 allows access from other devices in the network
    app.run(host='0.0.0.0', port=5000, debug=True)
