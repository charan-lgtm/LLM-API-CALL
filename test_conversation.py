from conversation import Conversation

chat = Conversation(max_messages=10)

for i in range(15):
    chat.add_message("user", f"Question {i + 1}")
    chat.add_message("assistant", f"Answer {i + 1}")

messages = chat.get_messages()

print("Total messages:", len(messages))
print("System prompt exists:", messages[0]["role"] == "system")
print("\nRemaining conversation:")

for message in messages:
    print(message["role"], ":", message["content"])

assert messages[0]["role"] == "system"
assert len(messages) <= 11
assert len(messages) == 11

print("\nAll conversation memory tests passed!")