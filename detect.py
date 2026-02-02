import cv2
import face_recognition
import numpy as np
from ultralytics import YOLO

img = face_recognition.load_image_file("faces/me.jpg")
enc = face_recognition.face_encodings(img)[0]

MY_FACE = [enc]

model = YOLO("yolov8n.pt")

def analyze(img_bytes):

    nparr = np.frombuffer(img_bytes, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    results_data = []

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    locs = face_recognition.face_locations(rgb)
    encs = face_recognition.face_encodings(rgb, locs)

    for (t,r,b,l), e in zip(locs, encs):

        match = face_recognition.compare_faces(
            MY_FACE, e, tolerance=0.5
        )

        if True in match:

            results_data.append({
                "type":"face",
                "name":"Адил.Б",
                "box":[l,t,r,b]
            })

    results = model(frame)

    for r in results:

        for box in r.boxes:

            x1,y1,x2,y2 = map(int, box.xyxy[0])
            cls = int(box.cls[0])
            label = model.names[cls]

            results_data.append({
                "type":"object",
                "name":label,
                "box":[x1,y1,x2,y2]
            })

    return results_data
