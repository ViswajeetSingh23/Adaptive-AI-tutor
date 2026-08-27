import cv2
from fer import FER
from adaptive_engine import get_adaptive_response

detector = FER(mtcnn=True)
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Could not open webcam")
    exit()

print("Adaptive AI Study Assistant started!")
print("Press Q to quit.")

while True:
    ret, frame = camera.read()

    if not ret:
        break

    results = detector.detect_emotions(frame)

    # Header
    cv2.putText(
        frame,
        "ADAPTIVE AI STUDY ASSISTANT",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    for result in results:

        x, y, w, h = result["box"]
        emotions = result["emotions"]

        # Get dominant emotion
        emotion = max(emotions, key=emotions.get)
        confidence = emotions[emotion]

        # Get adaptive response
        response = get_adaptive_response(
            emotion,
            confidence
        )

        # Face rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Emotion
        cv2.putText(
            frame,
            f"Emotion: {emotion}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        # Confidence
        cv2.putText(
            frame,
            f"Confidence: {confidence:.0%}",
            (20, 110),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        # State
        cv2.putText(
            frame,
            f"State: {response['state']}",
            (20, 145),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

        # Action
        cv2.putText(
            frame,
            f"Action: {response['action']}",
            (20, 180),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

        # Message
        cv2.putText(
            frame,
            response["message"],
            (20, 220),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 255),
            2
        )

    cv2.imshow(
        "Adaptive AI Study Assistant",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()