class SessionTracker:

    def __init__(self):
        self.questions_answered = 0
        self.correct_answers = 0
        self.emotions = []
        self.difficulty_changes = 0
        self.starting_difficulty = "easy"
        self.final_difficulty = "easy"

    def record_answer(self, correct):
        self.questions_answered += 1

        if correct:
            self.correct_answers += 1

    def record_emotion(self, emotion):
        self.emotions.append(emotion)

    def record_difficulty_change(self):
        self.difficulty_changes += 1

    def set_final_difficulty(self, difficulty):
        self.final_difficulty = difficulty

    def get_accuracy(self):
        if self.questions_answered == 0:
            return 0

        return (
            self.correct_answers /
            self.questions_answered
        ) * 100

    def get_main_emotion(self):
        if not self.emotions:
            return "unknown"

        return max(
            set(self.emotions),
            key=self.emotions.count
        )

    def show_report(self):

        accuracy = self.get_accuracy()
        main_emotion = self.get_main_emotion()

        print("\n")
        print("╔══════════════════════════════════╗")
        print("║       STUDY SESSION REPORT       ║")
        print("╠══════════════════════════════════╣")
        print(
            f"║ Questions:       "
            f"{self.questions_answered:<15}║"
        )
        print(
            f"║ Correct:         "
            f"{self.correct_answers:<15}║"
        )
        print(
            f"║ Accuracy:        "
            f"{accuracy:.1f}%{'':<12}║"
        )
        print(
            f"║ Main emotion:    "
            f"{main_emotion:<15}║"
        )
        print(
            f"║ Starting level:  "
            f"{self.starting_difficulty:<15}║"
        )
        print(
            f"║ Final level:     "
            f"{self.final_difficulty:<15}║"
        )
        print(
            f"║ Adaptations:     "
            f"{self.difficulty_changes:<15}║"
        )
        print("╚══════════════════════════════════╝")