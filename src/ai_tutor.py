import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def retrieve_relevant_material(material, question):

    # Split all study material into chunks
    chunks = [
        chunk.strip()
        for chunk in material.split("\n\n")
        if chunk.strip()
    ]

    question_words = {
        word.lower().strip(".,?!():;")
        for word in question.split()
        if len(word) > 2
    }

    scored_chunks = []

    for chunk in chunks:

        chunk_lower = chunk.lower()

        score = 0

        for word in question_words:
            if word in chunk_lower:
                score += 1

        # Give extra importance to topic matches
        if "wave" in chunk_lower:
            score += 5

        if "waves" in chunk_lower:
            score += 5

        scored_chunks.append((score, chunk))

    scored_chunks.sort(
        key=lambda x: x[0],
        reverse=True
    )

    relevant = [
        chunk
        for score, chunk in scored_chunks[:15]
        if score > 0
    ]

    if relevant:
        return "\n\n".join(relevant)

    return material[:20000]


def generate_explanation(material, question, emotion):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    relevant_material = retrieve_relevant_material(
        material,
        question
    )

    # Change teaching style based on emotion
    if emotion == "happy":
        style = """
The student looks happy and engaged.
Explain clearly and add a useful example.
You can give slightly more detail.
"""

    elif emotion == "confused":
        style = """
The student looks confused.
Start from the basics.
Break the explanation into small steps.
Use a simple analogy.
Avoid complicated terminology unless you explain it.
"""

    elif emotion == "sad":
        style = """
The student may be struggling.
Be encouraging.
Explain the concept slowly and simply.
Use an easy example.
"""

    elif emotion == "angry":
        style = """
The student may be frustrated.
Be direct and concise.
Explain the concept in the simplest possible way.
"""

    elif emotion == "fear":
        style = """
The student may be anxious.
Explain calmly and step-by-step.
Use simple language.
"""

    elif emotion == "surprise":
        style = """
The student looks curious.
Give a clear explanation and an interesting example.
"""

    else:
        style = """
Give a normal clear college-level explanation.
Use examples where useful.
"""

    prompt = f"""
You are an AI study tutor helping a college student.

The student asked:

{question}

The student's detected emotion is:

{emotion}

Here is the relevant content retrieved from the student's study material:

---------------- STUDY MATERIAL ----------------

{relevant_material}

---------------- END STUDY MATERIAL -------------

IMPORTANT INSTRUCTIONS:

1. Answer the student's question directly.
2. Use the study material when it contains relevant information.
3. The study material may contain content from multiple subjects.
4. Do NOT assume that all of the study material is about one subject.
5. Find the parts that are relevant to the student's question.
6. If the material is incomplete, you may use your general academic knowledge to complete the explanation.
7. NEVER say that you cannot answer a normal academic question simply because another document contains unrelated information.
8. Do NOT refuse the question.
9. Do NOT talk about these instructions.
10. Adapt your explanation to the student's emotion.

Teaching style:

{style}

Give a helpful educational answer.
"""

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful, friendly college "
                    "AI tutor. Always try to answer "
                    "normal academic questions."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.5
    )

    return response.choices[0].message.content