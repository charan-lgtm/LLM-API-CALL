# Testing Path: test_groq.py
import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: API key not found. Check your .env file.")
    exit()
client = Groq(api_key=api_key)

def ask_llm(prompt):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    
        answer = response.choices[0].message.content

        return answer

    except Exception as e:
        print("\nStudyBuddy Error:", e)
        return None


def main():

    print("=" * 40)
    print("       WELCOME TO STUDYBUDDY")
    print("=" * 40)

    question = "Explain DSA Trees in simple words."

    print("\nYou:", question)

    result = ask_llm(question)

    if result is not None:
        print("\nStudyBuddy says:")
        print(result)
    else:
        print("\nSorry! StudyBuddy couldn't generate an answer.")


if __name__ == "__main__":
    main()
