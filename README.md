# StudyBuddy – AI Study Assistant & Chatbot

Hi! 👋 Welcome to StudyBuddy.

StudyBuddy is an AI-powered study assistant that I developed using Python and the Groq API as part of my Generative AI internship at Skill Me.

The main idea behind this project is to create a chatbot that helps students learn new concepts, clear their doubts, and practise through quizzes. It can also remember previous messages during a conversation, making follow-up questions more meaningful.

## What can StudyBuddy do?

Here are some of the features I have implemented:

- **AI Chat:** Students can ask questions and get responses from the AI assistant.
- **Conversation Memory:** The chatbot remembers previous messages during a conversation and understands follow-up questions.
- **New Chat:** Start a new conversation whenever you want.
- **Chat History:** Previous conversations are saved and can be opened again from the sidebar.
- **Explain Mode:** Use `/explain topic` to get a simple explanation of a concept.
- **Quiz Mode:** Use `/quiz topic` to practise a topic with questions.
- **Summary Mode:** Use `/summary topic` to get a short summary.
- **Markdown Formatting:** AI responses are displayed with proper headings, lists, and code formatting.

## Technologies Used

- Python
- Flask
- Groq API
- SQLite
- HTML
- CSS
- JavaScript
- Marked.js
- DOMPurify
- python-dotenv

## Project Structure

StudyBuddy/
│
├── app.py
├── studybuddy.py
├── prompts.py
├── conversation.py
├── test_conversation.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── instance/
├── .env
├── .gitignore
└── README.md

## How to Run the Project

### 1. Clone the repository

git clone https://github.com/charan-lgtm/LLM-API-CALL.git

### 2. Open the project folder

cd LLM-API-CALL

### 3. Create a virtual environment

python -m venv .venv

### 4. Activate the virtual environment

For Windows PowerShell:

.venv\Scripts\Activate

### 5. Install the required libraries

pip install flask groq python-dotenv

### 6. Configure the API key

Create a .env file in the main project folder and add your Groq API key:

GROQ_API_KEY=your_groq_api_key

Replace the example value with your actual API key. Do not upload or share your API key publicly.

### 7. Run the web application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

### 8. Run the terminal chatbot

python studybuddy.py

## Available Chat Commands

- /explain topic – Explains a topic in simple words.
- /quiz topic – Generates quiz questions about a topic.
- /summary topic – Provides a short summary of a topic.
- /clear – Clears the terminal conversation.
- /help – Displays the available commands.

## How Conversation Memory Works

One of the important improvements I made in this project was adding conversation memory.

I created a separate Conversation class to manage messages from both the user and the AI assistant.

Each message is stored with its role and content. The conversation starts with a system prompt that defines how StudyBuddy should behave.

When a user asks a follow-up question, the previous messages are sent along with the new question to the Groq API. This helps the AI understand the context instead of treating every question as a completely new conversation.

I also added a history management feature that keeps the system prompt and the latest 10 conversation messages. This helps control the amount of context sent to the model.

In the web version, SQLite is used to save previous conversations so users can open them again from the chat history sidebar.

## Testing

I created a separate test file to check the conversation memory functionality.

Run the test using:

python test_conversation.py

The test checks whether the system prompt is preserved and whether older messages are trimmed correctly.

## What I Learned

While working on StudyBuddy, I gained practical experience with:

- Writing system prompts for AI assistants.
- Creating reusable prompt templates.
- Integrating an LLM API with Python.
- Maintaining conversation context.
- Managing message history.
- Controlling context length.
- Building a chatbot interface using Flask and JavaScript.
- Saving conversations using SQLite.

This project helped me understand the difference between a simple LLM API call and an AI assistant that can maintain a conversation.

## Future Improvements

I would like to continue improving StudyBuddy by adding more learning features and making the chatbot more useful for students.

## Developer

K Charan

GitHub: https://github.com/charan-lgtm

Developed as part of the Skill Me Generative AI Internship – Week 2. 🚀