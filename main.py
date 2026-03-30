import csv
import os
from datetime import datetime

import cv2
import face_recognition
import numpy as np


IMAGES_DIR = "images"
ATTENDANCE_FILE = "attendance.csv"
FRAME_SCALE = 0.5
MATCH_TOLERANCE = 0.48
DETECTION_MODEL = "hog"
UPSAMPLE_TIMES = 1


def load_images(images_path=IMAGES_DIR):
    """Load all images from the images folder and extract class names from filenames."""
    images = []
    class_names = []

    if not os.path.isdir(images_path):
        print(f"[INFO] Images folder '{images_path}' not found. Creating it now.")
        os.makedirs(images_path, exist_ok=True)
        return images, class_names

    valid_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

    for file_name in os.listdir(images_path):
        file_path = os.path.join(images_path, file_name)

        if not os.path.isfile(file_path):
            continue

        name, ext = os.path.splitext(file_name)
        if ext.lower() not in valid_extensions:
            continue

        image = cv2.imread(file_path)
        if image is None:
            print(f"[WARNING] Could not read image: {file_name}")
            continue

        images.append(image)
        class_names.append(name.strip().title())

    return images, class_names


def encode_faces(images, class_names):
    """Encode known faces. Skip images where no face is found."""
    known_encodings = []
    filtered_names = []

    for image, name in zip(images, class_names):
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        # Use one upsample for better robustness on smaller/low-detail faces.
        face_encodings = face_recognition.face_encodings(
            rgb_image, num_jitters=1, model="small"
        )

        if not face_encodings:
            print(f"[WARNING] No face found in image for '{name}'. Skipping this file.")
            continue

        known_encodings.append(face_encodings[0])
        filtered_names.append(name)

    return known_encodings, filtered_names


def mark_attendance(name, marked_names, attendance_file=ATTENDANCE_FILE):
    """Mark attendance with timestamp once per session for each recognized person."""
    if name == "Unknown" or name in marked_names:
        return

    file_exists = os.path.exists(attendance_file)

    with open(attendance_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(attendance_file) == 0:
            writer.writerow(["Name", "Time"])

        current_time = datetime.now().strftime("%H:%M:%S")
        writer.writerow([name, current_time])

    marked_names.add(name)
    print(f"[ATTENDANCE] Marked for {name} at {current_time}")


def run_attendance_system():
    """Main loop: capture webcam feed, detect/recognize faces, and mark attendance."""
    print("[INFO] Loading images...")
    images, class_names = load_images(IMAGES_DIR)

    if not images:
        print("[ERROR] No valid images found in the 'images/' folder.")
        print("[INFO] Add at least one face image and restart.")
        return

    print("[INFO] Encoding known faces...")
    known_encodings, known_names = encode_faces(images, class_names)

    if not known_encodings:
        print("[ERROR] No face encodings generated. Ensure images contain clear faces.")
        return

    print("[INFO] Starting webcam...")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Could not access webcam.")
        return

    marked_names = set()
    process_this_frame = True
    face_locations = []
    face_names = []

    print("[INFO] Press 'q' to quit.")

    while True:
        success, frame = cap.read()
        if not success:
            print("[WARNING] Could not read frame from webcam.")
            break

        if process_this_frame:
            # Resize frame for faster face recognition processing.
            small_frame = cv2.resize(frame, (0, 0), fx=FRAME_SCALE, fy=FRAME_SCALE)
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

            face_locations = face_recognition.face_locations(
                rgb_small_frame,
                number_of_times_to_upsample=UPSAMPLE_TIMES,
                model=DETECTION_MODEL,
            )
            face_encodings = face_recognition.face_encodings(
                rgb_small_frame, face_locations, num_jitters=1, model="small"
            )

            # Reset names for this processed frame only to avoid stale labels.
            current_face_names = []

            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(
                    known_encodings, face_encoding, tolerance=MATCH_TOLERANCE
                )
                face_distances = face_recognition.face_distance(known_encodings, face_encoding)

                name = "Unknown"
                if len(face_distances) > 0:
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index] and face_distances[best_match_index] <= MATCH_TOLERANCE:
                        name = known_names[best_match_index]

                current_face_names.append(name)
                mark_attendance(name, marked_names, ATTENDANCE_FILE)

            face_names = current_face_names

        process_this_frame = not process_this_frame

        if not face_locations:
            cv2.putText(
                frame,
                "No face detected",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2,
            )

        for (top, right, bottom, left), name in zip(face_locations, face_names):
            # Scale back up face locations since the frame we processed was resized.
            top = int(top / FRAME_SCALE)
            right = int(right / FRAME_SCALE)
            bottom = int(bottom / FRAME_SCALE)
            left = int(left / FRAME_SCALE)

            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.rectangle(frame, (left, bottom - 30), (right, bottom), color, cv2.FILLED)
            cv2.putText(
                frame,
                name,
                (left + 6, bottom - 8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

        cv2.imshow("Smart Attendance System", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_attendance_system()
