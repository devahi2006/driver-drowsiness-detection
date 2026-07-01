import cv2
import mediapipe as mp
import math
from pygame import mixer
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ALARM_FILE = os.path.join(BASE_DIR, "alarm.wav")

mixer.init()
mixer.music.load(ALARM_FILE)

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True
)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

UPPER_LIP = 13
LOWER_LIP = 14

EAR_THRESHOLD = 0.23
EAR_CONSEC_FRAMES = 20
YAWN_THRESHOLD = 25

COUNTER = 0
ALARM_ON = False


def euclidean(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)


def eye_aspect_ratio(eye):
    A = euclidean(eye[1], eye[5])
    B = euclidean(eye[2], eye[4])
    C = euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)


def process_frame(frame):
    global COUNTER, ALARM_ON

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    status = "Awake"

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:

            points = [(int(lm.x * w), int(lm.y * h)) for lm in face_landmarks.landmark]

            left_eye = [points[i] for i in LEFT_EYE]
            right_eye = [points[i] for i in RIGHT_EYE]

            leftEAR = eye_aspect_ratio(left_eye)
            rightEAR = eye_aspect_ratio(right_eye)

            ear = (leftEAR + rightEAR) / 2.0

            if ear < EAR_THRESHOLD:
                COUNTER += 1

                if COUNTER >= EAR_CONSEC_FRAMES:
                    status = "Drowsy"

                    if not ALARM_ON:
                        mixer.music.play(-1)
                        ALARM_ON = True
            else:
                COUNTER = 0
                if ALARM_ON:
                    mixer.music.stop()
                    ALARM_ON = False

            # Yawn detection
            upper_lip = points[UPPER_LIP]
            lower_lip = points[LOWER_LIP]

            mouth_open = abs(upper_lip[1] - lower_lip[1])

            if mouth_open > YAWN_THRESHOLD:
                status = "Yawning"

            # Display text
            cv2.putText(frame, status, (20, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

    return frame, status