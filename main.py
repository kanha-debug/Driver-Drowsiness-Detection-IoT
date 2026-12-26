import cv2
import winsound
import numpy as np
import time
import tensorflow as tf
from tensorflow.keras.models import load_model  # type: ignore

# Limit TensorFlow CPU memory use
tf.config.threading.set_inter_op_parallelism_threads(1)
tf.config.threading.set_intra_op_parallelism_threads(1)

# Load CNN model
model = load_model("drowsiness_model.h5", compile=False)

# Load face and eye detectors
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

alarm_playing = False  # Not used anymore
eyes_closed_start_time = None
last_alarm_time = 0
IMG_SIZE = 64

def start_alarm():
    print("Playing alarm sound")
    winsound.Beep(2000, 2000)  # 2 second beep at 2000 Hz


def stop_alarm():
    # No need to stop beep since it's synchronous
    pass

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))

    eyes_closed = False
    status = "ALERT 😊"
    color = (0, 255, 0)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=2, minSize=(20, 20))
        print(f"Eyes detected in face: {len(eyes)}")

        if len(eyes) == 0:
            eyes_closed = True
            print("No eyes detected, assuming closed")
            break

        for (ex, ey, ew, eh) in eyes:
            eye_roi = roi_color[ey:ey+eh, ex:ex+ew]
            eye_resized = cv2.resize(eye_roi, (64, 64)) / 255.0
            eye_input = np.expand_dims(eye_resized, axis=0)

            pred = model.predict(eye_input, verbose=0)
            pred_class = np.argmax(pred)

            print(f"Eye prediction: {pred_class} (0=closed, 1=open)")

            if pred_class == 0:  # 0 = closed
                eyes_closed = True
                break
        if eyes_closed:
            break

    print(f"Faces detected: {len(faces)}, Eyes closed: {eyes_closed}")

    # Logic
    if eyes_closed:
        if eyes_closed_start_time is None:
            eyes_closed_start_time = time.time()
            print("Eyes closed started")

        elapsed = time.time() - eyes_closed_start_time
        print(f"Elapsed time: {elapsed:.1f}s")

        if elapsed >= 2:
            status = "DROWSY 😴"
            color = (0, 0, 255)

            time_since_last = time.time() - last_alarm_time
            print(f"Time since last alarm: {time_since_last:.1f}s")

            if time_since_last >= 5:
                print("Alarm triggered")
                last_alarm_time = time.time()
                start_alarm()
        else:
            status = "ALERT 😊"
            color = (0, 255, 0)
    else:
        if eyes_closed_start_time is not None:
            print("Eyes opened, stopping alarm")
        eyes_closed_start_time = None
        stop_alarm()
        status = "ALERT 😊"
        color = (0, 255, 0)

    cv2.putText(frame, status, (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("CNN Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()