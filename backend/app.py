from flask import Flask, Response, render_template, jsonify
import cv2
from detector import process_frame, get_alert
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

camera = None
camera_running = False


def generate_frames():
    global camera_running

    while camera_running:
        success, frame = camera.read()
        if not success:
            break

        frame = process_frame(frame)

        _, buffer = cv2.imencode(".jpg", frame)
        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" +
            buffer.tobytes() +
            b"\r\n"
        )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/video")
def video():
    if not camera_running:
        return "Camera not running", 404

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/start", methods=["POST"])
def start():
    global camera, camera_running
    if not camera_running:
        camera = cv2.VideoCapture(0)
        camera_running = True
    return jsonify({"status": "started"})


@app.route("/stop", methods=["POST"])
def stop():
    global camera, camera_running
    camera_running = False
    if camera:
        camera.release()
        camera = None
    return jsonify({"status": "stopped"})


@app.route("/alert")
def alert():
    return jsonify(get_alert())


if __name__ == "__main__":
    app.run(debug=True)
