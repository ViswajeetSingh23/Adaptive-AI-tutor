def get_adaptive_response(emotion, confidence):
    """
    Decide how the study assistant should respond
    based on the student's detected emotion.
    """

    emotion = emotion.lower()

    if emotion == "happy":
        return {
            "state": "Engaged",
            "message": "You're doing well! Let's increase the difficulty.",
            "action": "increase_difficulty"
        }

    elif emotion == "neutral":
        return {
            "state": "Focused",
            "message": "You seem focused. Let's continue.",
            "action": "continue"
        }

    elif emotion == "sad":
        return {
            "state": "Low Engagement",
            "message": "Let's slow down and try an easier question.",
            "action": "decrease_difficulty"
        }

    elif emotion == "angry":
        return {
            "state": "Frustrated",
            "message": "It looks like you're frustrated. Here's a hint.",
            "action": "give_hint"
        }

    elif emotion == "fear":
        return {
            "state": "Anxious",
            "message": "Don't worry. Let's break this problem into smaller steps.",
            "action": "simplify"
        }

    elif emotion == "surprise":
        return {
            "state": "Surprised",
            "message": "Interesting! Let's explore this concept further.",
            "action": "explain_more"
        }

    elif emotion == "disgust":
        return {
            "state": "Disengaged",
            "message": "Let's try a different approach to this topic.",
            "action": "change_approach"
        }

    else:
        return {
            "state": "Unknown",
            "message": "Let's continue studying.",
            "action": "continue"
        }