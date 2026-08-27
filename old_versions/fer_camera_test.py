import cv2
from fer import FER

print("Loading FER...")

detector = FER(mtcnn=False)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("❌ Camera could not open")
    exit()

print("✅ Camera opened!")
print("Look at the camera.")
print("Press Q to quit.")

while True:

    ret, frame = camera.read()

    if not ret:
        print("❌ Could not read frame")
        break

    # Show camera immediately
    cv2.imshow("FER Test", frame)

    # Keep window responsive
    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    # Analyze only when the camera is running
    results = detector.detect_emotions(frame)

    if results:

        emotions = results[0]["emotions"]

        emotion = max(
            emotions,
            key=emotions.get
        )

        confidence = emotions[emotion]

        print(
            f"Emotion: {emotion} "
            f"Confidence: {confidence:.2f}"
        )

camera.release()
cv2.destroyAllWindows()