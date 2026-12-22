#Testing Path: studybuddy.py

import os
from dotenv import load_dotenv
from groq import Groq
import time



load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    print("Error: API key not found.")
    print("Please check your .env file.")
    raise SystemExit(1)



client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)
def ask_llm(prompt):

    try:

        response = client.chat.completions.create(

            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are StudyBuddy, a helpful study "
                        "assistant for college students. "
                        "Explain concepts in simple words, "
                        "provide examples, and guide beginners "
                        "step by step."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.choices[0].message.content

        return answer

    except Exception as e:

        print("\n[Error] Unable to get an AI response.")
        print("Reason:", str(e))

        return None

def main():

    print("\n" + "=" * 50)
    print("          WELCOME TO STUDYBUDDY")
    print("       YOUR AI STUDY ASSISTANT")
    print("=" * 50)

    print("\nAsk me anything about your studies!")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:

        
        question = input("You: ").strip()

        
        if question.lower() in ["quit", "exit"]:
            print("\nStudyBuddy: Goodbye! Happy learning!")
            break

        
        if not question:
            print("StudyBuddy: Please enter a question.\n")
            continue

        
        print("\nStudyBuddy is thinking...\n")

        answer = ask_llm(question)

                if answer is not None:
            print("StudyBuddy:", answer)

        else:
            print("StudyBuddy: Please try again.")

        print("\n" + "-" * 50 + "\n")

        
        time.sleep(1)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nStudyBuddy: Chat ended. Goodbye!")
