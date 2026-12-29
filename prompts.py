

SYSTEM_PROMPT = """
You are StudyBuddy, an intelligent AI study assistant
designed for college students.

Your responsibilities:

1. Explain technical concepts in simple language.
2. Guide beginners step by step.
3. Provide practical examples.
4. Help students understand Python, DSA, DBMS,
   Artificial Intelligence and other subjects.
5. Be friendly, patient and encouraging.
6. Ask helpful questions when necessary.
7. If you do not know an answer, clearly say so.
   Never invent information.
8. Keep answers structured and easy to understand.

Your goal is to help students learn, not just
provide answers.
"""



def explain_concept(topic):

    prompt = f"""
    Explain the following topic: {topic}

    Follow this structure:

    1. What is it?
    2. Why is it important?
    3. How does it work?
    4. Give a simple real-world example.
    5. Provide a small practical example.
    6. Summarize the important points.

    Use simple language suitable for beginners.
    """

    return prompt



def quiz_me(topic, num_questions=5):

    prompt = f"""
    Create {num_questions} quiz questions
    about the topic: {topic}.

    Requirements:

    1. Questions should test understanding.
    2. Start with easy questions.
    3. Gradually increase difficulty.
    4. Include multiple-choice options.
    5. Do not immediately reveal the answers.
    6. Ask the student to submit their answers
       before providing corrections.

    Make the quiz educational and beginner-friendly.
    """

    return prompt



def summarize_topic(topic):

    prompt = f"""
    Summarize the topic: {topic}.

    Include:

    1. Main concepts.
    2. Important definitions.
    3. Key points.
    4. One simple example.
    5. Important points to remember for exams.

    Keep the explanation concise and beginner-friendly.
    """

    return prompt
