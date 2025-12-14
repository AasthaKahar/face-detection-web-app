# app.py
from flask import Flask, render_template, Response, request, jsonify
import cv2
import os

app = Flask(__name__)

# Create folder to save faces if it doesn't exist
if not os.path.exists('captured_faces'):
    os.makedirs('captured_faces')

camera = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
capture_counter = 0

def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    # List all captured face images to display in gallery
    images = os.listdir('captured_faces')
    images.sort(key=lambda x: int(x.split('_')[1].split('.')[0]))
    return render_template('index.html', images=images)

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/capture', methods=['POST'])
def capture():
    global capture_counter
    success, frame = camera.read()
    if success:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        saved_files = []
        for (x, y, w, h) in faces:
            face_img = frame[y:y+h, x:x+w]
            filename = f"captured_faces/face_{capture_counter}.jpg"
            cv2.imwrite(filename, face_img)
            saved_files.append(filename)
            capture_counter += 1
        return jsonify({'status': 'success', 'files': saved_files})
    return jsonify({'status': 'fail'})
if __name__ == "__main__":
    app.run(debug=True)

