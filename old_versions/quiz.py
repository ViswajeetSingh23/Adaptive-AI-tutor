from questions import get_questions


def run_quiz(difficulty="easy"):
    questions = get_questions(difficulty)

    score = 0

    print("\n==============================")
    print("   ADAPTIVE AI STUDY ASSISTANT")
    print("==============================")
    print(f"Difficulty: {difficulty.upper()}")
    print()

    for number, q in enumerate(questions, start=1):

        print(f"Question {number}: {q['question']}")
        print()

        for index, option in enumerate(q["options"], start=1):
            print(f"{index}. {option}")

        print()

        while True:
            answer = input("Your answer (1-4): ")

            if answer in ["1", "2", "3", "4"]:
                break

            print("Please enter 1, 2, 3, or 4.")

        selected_answer = q["options"][int(answer) - 1]

        if selected_answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {q['answer']}")

        print()

    print("==============================")
    print(f"Final Score: {score}/{len(questions)}")
    print("==============================")

    return score


if __name__ == "__main__":
    run_quiz("easy")