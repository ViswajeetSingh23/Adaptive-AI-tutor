from questions import get_questions
from difficulty_manager import adjust_difficulty
from realtime_adaptation import RealTimeEmotion
from session_tracker import SessionTracker


def run_adaptive_session():

    difficulty = "easy"

    tracker = SessionTracker()
    tracker.starting_difficulty = difficulty

    emotion_monitor = RealTimeEmotion()

    print("=" * 50)
    print("       ADAPTIVE AI STUDY ASSISTANT")
    print("=" * 50)

    print(f"\nStarting difficulty: {difficulty.upper()}")

    if not emotion_monitor.start_camera():
        print("❌ Camera could not start.")
        return

    score = 0
    questions_answered = 0

    # Start with easy questions
    question_number = 1

    try:

        while questions_answered < 5:

            # Get questions for CURRENT difficulty
            questions = get_questions(difficulty)

            # Pick a question
            question_index = questions_answered % len(questions)
            q = questions[question_index]

            print("\n" + "-" * 50)
            print(
                f"📚 Question {question_number} "
                f"| Difficulty: {difficulty.upper()}"
            )
            print("-" * 50)

            print(q["question"])

            for index, option in enumerate(
                q["options"],
                start=1
            ):
                print(f"{index}. {option}")

            # Get answer
            while True:

                answer = input("\nYour answer (1-4): ")

                if answer in ["1", "2", "3", "4"]:
                    break

                print("Please enter 1, 2, 3, or 4.")

            selected_answer = q["options"][int(answer) - 1]

            # Check answer
            if selected_answer == q["answer"]:

                print("✅ Correct!")

                score += 1
                tracker.record_answer(True)

            else:

                print(
                    f"❌ Wrong! "
                    f"Correct answer: {q['answer']}"
                )

                tracker.record_answer(False)

            questions_answered += 1
            question_number += 1

            # Detect emotion
            print("\n📷 Checking your emotional state...")

            emotion = emotion_monitor.get_emotion()

            tracker.record_emotion(emotion)

            # Calculate new difficulty
            new_difficulty = adjust_difficulty(
                difficulty,
                score,
                questions_answered,
                emotion
            )

            # Change difficulty
            if new_difficulty != difficulty:

                print(
                    f"\n🎯 Difficulty changed: "
                    f"{difficulty.upper()} → "
                    f"{new_difficulty.upper()}"
                )

                tracker.record_difficulty_change()

                difficulty = new_difficulty

            else:

                print(
                    f"\n🎯 Difficulty remains: "
                    f"{difficulty.upper()}"
                )

        print("\n" + "=" * 50)
        print("          SESSION COMPLETE")
        print("=" * 50)

    finally:

        if not emotion_monitor.start_camera():
         print("❌ Camera could not start.")
         return

    tracker.set_final_difficulty(difficulty)

    print(f"\n📊 Final Score: {score}/{questions_answered}")
    print(f"🎯 Final Difficulty: {difficulty.upper()}")

    tracker.show_report()


if __name__ == "__main__":
    run_adaptive_session()