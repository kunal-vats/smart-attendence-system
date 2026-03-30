# Project Report: Smart Attendance System Using Face Recognition

## 1. Problem Statement

In many classrooms and student groups, attendance is still taken manually. This process consumes time in every session and can introduce human errors, such as incorrect entries, duplicate entries, or missed records. In larger groups, the process also interrupts teaching flow.

The chosen problem is to automate attendance marking through face recognition using a regular webcam.

## 2. Why This Problem Matters

This problem is relevant to daily academic life and aligns with practical software engineering goals:
- reduce repetitive manual work
- improve accuracy and consistency
- create a reusable system for regular sessions

It also directly applies course concepts in Python programming, computer vision, and basic software design.

## 3. Proposed Solution

The solution is a Python-based real-time attendance system that:
- loads known face images from an images folder
- treats each image filename as that person’s name
- computes face encodings for all known persons
- captures webcam frames in real time
- detects and recognizes faces in each frame
- displays bounding boxes and labels on the live feed
- records attendance in attendance.csv with current timestamp
- ensures each recognized person is marked once per session

Unknown faces are labeled as Unknown and are not written to attendance.

## 4. Technical Approach

### 4.1 Technology Stack

- Python
- OpenCV (video capture, frame rendering, drawing overlays)
- face_recognition (face detection, encodings, similarity matching)
- NumPy (distance and index operations)
- CSV file handling for attendance records

### 4.2 Software Structure

Main functional units in main.py:
- load_images(): loads valid image files and extracts names from filenames
- encode_faces(): converts images to face encodings, skipping invalid images
- mark_attendance(): appends name and timestamp to CSV once per session
- run_attendance_system(): real-time webcam loop, recognition, UI display

### 4.3 Recognition Pipeline

1. Read known images and names
2. Encode known faces at startup
3. Open webcam stream
4. Resize frame for faster processing
5. Detect face locations
6. Encode detected faces
7. Compare with known encodings and compute best match distance
8. Label known face or Unknown
9. Mark attendance for known face if not already marked

## 5. Key Design Decisions

1. CSV as storage
Chosen for simplicity, readability, and easy verification.

2. Session-based duplicate prevention
A set tracks already marked names to prevent multiple writes in one run.

3. Frame scaling
Frames are resized before processing to maintain near real-time speed.

4. Tunable threshold and detector settings
Matching tolerance and detection upsample parameters are configurable in constants for quick calibration.

5. Modular code
Functions are separated for readability and beginner-friendly maintenance.

## 6. Challenges Faced and Fixes

1. Runtime compatibility issue with face_recognition_models
- Issue: dependency expected pkg_resources in this Python environment.
- Fix: pinned setuptools version below 81 in requirements.

2. Unstable recognition labels in frame loop
- Issue: recognized names were not reset correctly per processed frame.
- Fix: names list is rebuilt for each processed frame and then assigned.

3. Practical detection sensitivity
- Issue: smaller frame scaling reduced reliability in low-light conditions.
- Fix: tuned scale and threshold values for better consistency.

## 7. Results

The system runs successfully with known face images and performs live recognition from webcam.

Observed outcomes:
- known users are detected and labeled
- attendance is logged with time
- unknown faces are handled gracefully
- no-face frames show clear status message

## 8. Limitations

- Accuracy depends on lighting, camera quality, and training images.
- Current storage is local CSV only; no database or dashboard.
- Session duplicate logic resets when app restarts.

## 9. Future Improvements

- Add daily duplicate control (one mark per day across restarts)
- Save unknown face snapshots for review
- Add confidence score in UI
- Add SQLite backend and analytics dashboard
- Add liveness checks to reduce spoofing risk

## 10. Learning Reflection

This project provided practical understanding of the complete CV pipeline from data preparation to real-time inference and logging. It also reinforced software engineering practices: modular structure, debugging dependencies, and writing documentation for usability.

A key learning was balancing speed and accuracy in real-time systems, and making incremental configuration improvements based on actual runtime behavior.

## 11. Conclusion

The final solution is purposeful, functional, and aligned with course outcomes. It addresses a real problem using relevant concepts while remaining simple enough to deploy and understand. The project demonstrates not just implementation, but also iterative improvement and reflection.
