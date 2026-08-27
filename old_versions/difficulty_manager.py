def adjust_difficulty(current_difficulty, score, total_questions, emotion):
    """
    Adjust difficulty using both quiz performance and emotion.
    """

    difficulties = ["easy", "medium", "hard"]

    current_index = difficulties.index(current_difficulty)

    percentage = score / total_questions

    # Student is doing well and appears engaged
    if percentage >= 0.7 and emotion in ["happy", "neutral", "surprise"]:
        if current_index < len(difficulties) - 1:
            return difficulties[current_index + 1]

    # Student is struggling or frustrated
    if percentage < 0.5 or emotion in ["sad", "angry", "fear"]:
        if current_index > 0:
            return difficulties[current_index - 1]

    # Otherwise keep the same difficulty
    return current_difficulty