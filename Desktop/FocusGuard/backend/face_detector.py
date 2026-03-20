import cv2

# face model load
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

def detect_face():
    cap = cv2.VideoCapture(0)  # open camera

    ret, frame = cap.read()
    if not ret:
        cap.release()
        return False

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    cap.release()

    return len(faces) > 0