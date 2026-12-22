

const chatMessages = document.getElementById("chatMessages");

const userInput = document.getElementById("userInput");

const sendBtn = document.getElementById("sendBtn");



function displayMessage(sender, message) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message");

    const avatar = document.createElement("div");
    avatar.classList.add("avatar");

    const contentDiv = document.createElement("div");
    contentDiv.classList.add("message-content");

    const heading = document.createElement("h4");
    const paragraph = document.createElement("p");

    if (sender === "user") {

        messageDiv.classList.add("user-message");

        heading.textContent = "You";

    } else {

        messageDiv.classList.add("bot-message");

        avatar.textContent = "🎓";

        heading.textContent = "StudyBuddy";
    }

    paragraph.textContent = message;

    contentDiv.appendChild(heading);
    contentDiv.appendChild(paragraph);

    if (sender === "bot") {
        messageDiv.appendChild(avatar);
    }

    messageDiv.appendChild(contentDiv);

    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;

}




async function sendMessage() {

    const question = userInput.value.trim();

   
    if (!question) {
        return;
    }

    
    displayMessage("user", question);

    userInput.value = "";
    sendBtn.disabled = true;
    sendBtn.textContent = "Thinking...";

    const loadingDiv = document.createElement("div");

    loadingDiv.classList.add("message", "bot-message");
    loadingDiv.id = "loadingMessage";

    const loadingText = document.createElement("div");

    loadingText.classList.add("message-content");

    const loadingParagraph = document.createElement("p");

    loadingParagraph.textContent = "StudyBuddy is thinking...";

    loadingText.appendChild(loadingParagraph);
    loadingDiv.appendChild(loadingText);

    chatMessages.appendChild(loadingDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;


    try {

        
        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: question
            })

        });


        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                data.error || "Something went wrong."
            );

        }

        
        displayMessage("bot", data.reply);


    } catch (error) {

        displayMessage(
            "bot",
            "Sorry! " + error.message
        );

    } finally {
        loadingDiv.remove();

        
        sendBtn.disabled = false;
        sendBtn.textContent = "Send ➤";

        userInput.focus();

    }

}



function clearChat() {

    chatMessages.innerHTML = "";

    displayMessage(
        "bot",
        "Hello! 👋 Welcome back to StudyBuddy. What would you like to learn today?"
    );

}



userInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();

    }

});
