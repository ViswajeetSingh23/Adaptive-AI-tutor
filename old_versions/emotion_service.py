import cv2
from fer import FER


class EmotionService:

    def __init__(self):
        self.detector = FER(mtcnn=True)

    def detect_emotion(self):
        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            print("❌ Could not open webcam")
            return "neutral"

        print("\n📷 Camera started.")
        print("Look at the camera for a few seconds.")
        print("Press Q to finish emotion detection.")

        detected_emotions = []

        while True:
            ret, frame = camera.read()

            if not ret:
                break

            results = self.detector.detect_emotions(frame)

            if results:
                emotions = results[0]["emotions"]

                emotion = max(
                    emotions,
                    key=emotions.get
                )

                confidence = emotions[emotion]

                detected_emotions.append(emotion)

                cv2.putText(
                    frame,
                    f"Emotion: {emotion}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Confidence: {confidence:.0%}",
                    (20, 75),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

            cv2.imshow(
                "Emotion Detection",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        camera.release()
        cv2.destroyAllWindows()

        if detected_emotions:
            # Use the most frequently detected emotion
            final_emotion = max(
                set(detected_emotions),
                key=detected_emotions.count
            )

            return final_emotion

        return "neutral"


if __name__ == "__main__":
    service = EmotionService()

    emotion = service.detect_emotion()

    print(f"\n🎯 Final detected emotion: {emotion}")