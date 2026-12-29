import os
from dotenv import load_dotenv
from groq import Groq
from conversation import Conversation
from prompts import explain_concept, quiz_me, summarize_topic

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: API key not found. Check your .env file.")
    raise SystemExit(1)

client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)

def ask_llm(messages):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages
        )

        return response.choices[0].message.content

    except Exception as e:
        print("\nError:", str(e))
        return None


def main():
    conversation = Conversation(max_messages=10)

    print("\n" + "=" * 50)
    print("          WELCOME TO STUDYBUDDY")
    print("       YOUR AI STUDY ASSISTANT")
    print("=" * 50)

    print("\nAvailable Commands:")
    print("/explain <topic> - Explain a concept")
    print("/quiz <topic> - Generate a quiz")
    print("/summary <topic> - Summarize a topic")
    print("/clear - Clear conversation memory")
    print("/help - Show commands")
    print("quit - Exit StudyBuddy\n")

    while True:
        question = input("You: ").strip()

        if question.lower() in ["quit", "exit"]:
            print("\nStudyBuddy: Goodbye! Happy learning!")
            break

        if not question:
            print("StudyBuddy: Please enter a question.\n")
            continue

        if question.lower() == "/help":
            print("\nUse /explain, /quiz, /summary or ask a normal question.\n")
            continue

        if question.lower() == "/clear":
            conversation.clear()
            print("\nStudyBuddy: Conversation memory cleared.\n")
            continue

        if question.startswith("/explain "):
            prompt = explain_concept(question[9:].strip())

        elif question.startswith("/quiz "):
            prompt = quiz_me(question[6:].strip())

        elif question.startswith("/summary "):
            prompt = summarize_topic(question[9:].strip())

        else:
            prompt = question

        if not prompt.strip():
            print("StudyBuddy: Please provide a topic.\n")
            continue

        conversation.add_message("user", prompt)

        print("\nStudyBuddy is thinking...\n")

        answer = ask_llm(conversation.get_messages())

        if answer is not None:
            conversation.add_message("assistant", answer)
            print("StudyBuddy:", answer)
        else:
            print("StudyBuddy: Please try again.")

        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nStudyBuddy: Chat ended. Goodbye!")