from document_loader import load_study_material
from emotion_detector import detect_emotion
from ai_tutor import generate_explanation


print("🧠 Adaptive AI Study Assistant")
print("=" * 50)

# Load study material
material = load_study_material(
    "data/study_material"
)

print("📚 Study material loaded.")
print()


while True:

    # Ask question
    question = input(
        "💬 Ask your question "
        "(type 'exit' to quit): "
    )

    if question.lower().strip() == "exit":
        print("\n👋 Study session ended.")
        break

    if not question.strip():
        print("⚠️ Please enter a question.")
        continue

    # Detect emotion
    print()
    print("📷 Starting camera...")

    emotion = detect_emotion()

    print()
    print(
        f"😊 Detected emotion: {emotion}"
    )

    # Generate answer
    print()
    print(
        "🤖 Generating adaptive explanation..."
    )

    answer = generate_explanation(
        material,
        question,
        emotion
    )

    print()
    print("=" * 50)
    print("📖 AI TUTOR")
    print("=" * 50)
    print(answer)
    print("=" * 50)
    print()