from prompts import SYSTEM_PROMPT

class Conversation:

    def __init__(self, max_messages=10):
        self.max_messages = max_messages
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    def add_message(self, role, content):
        if role not in ["user", "assistant"]:
            raise ValueError("Invalid message role.")

        message = {
            "role": role,
            "content": content
        }

        self.messages.append(message)
        self.trim_history()

    def trim_history(self):
        system_message = self.messages[0]
        conversation_messages = self.messages[1:]
        conversation_messages = conversation_messages[-self.max_messages:]
        self.messages = [system_message] + conversation_messages

    def get_messages(self):
        return self.messages

    def clear(self):
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]


if __name__ == "__main__":
    chat = Conversation()

    chat.add_message("user", "What is Python?")
    chat.add_message("assistant", "Python is a programming language.")
    chat.add_message("user", "Give me an example.")
    chat.add_message("assistant", "Here is a simple Python example.")

    print("\nSTUDYBUDDY CONVERSATION HISTORY")

    for message in chat.get_messages():
        print("\nRole:", message["role"])
        print("Content:", message["content"])