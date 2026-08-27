import cv2
import time
from fer import FER


def detect_emotion():

    print("\n📷 Starting camera...")

    # FER with MTCNN
    detector = FER(mtcnn=True)

    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not camera.isOpened():
        print("❌ Could not open camera.")
        return "neutral"

    print("✅ Camera opened!")
    print("👤 Look at the camera for a few seconds...")

    detected = []

    start_time = time.time()

    while time.time() - start_time < 8:

        ret, frame = camera.read()

        if not ret:
            continue

        # Ask FER to detect faces + emotions
        results = detector.detect_emotions(frame)

        # Draw results
        for result in results:

            x, y, w, h = result["box"]

            emotions = result["emotions"]

            emotion = max(
                emotions,
                key=emotions.get
            )

            confidence = emotions[emotion]

            detected.append(emotion)

            # Green face rectangle
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                3
            )

            # Emotion text
            cv2.putText(
                frame,
                f"{emotion} ({confidence:.0%})",
                (x, max(y - 10, 30)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )

        # Instructions
        cv2.putText(
            frame,
            "Look at camera - detecting emotion",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow(
            "Adaptive AI Tutor - Emotion Detection",
            frame
        )

        # Q closes camera
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

    # Determine final emotion
    if detected:

        final_emotion = max(
            set(detected),
            key=detected.count
        )

        print(
            f"😊 Final detected emotion: {final_emotion}"
        )

        return final_emotion

    print("⚠️ No face detected.")

    return "neutral"