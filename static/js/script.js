
const chatMessages = document.getElementById("chatMessages");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");
const chatHistory = document.getElementById("chatHistory");
const chatTitle = document.getElementById("chatTitle");
const welcomeScreen = document.getElementById("welcomeScreen");

const sidebar = document.getElementById("sidebar");
const menuBtn = document.getElementById("menuBtn");
const closeSidebarBtn = document.getElementById("closeSidebarBtn");
const sidebarOverlay = document.getElementById("sidebarOverlay");

let currentChatId = null;
let isSending = false;

if (typeof window.marked !== "undefined") {
    window.marked.setOptions({
        gfm: true,
        breaks: true
    });
}

async function apiRequest(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {})
        }
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Something went wrong.");
    }

    return data;
}

function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function displayWelcomeScreen() {
    chatMessages.innerHTML = "";
    chatMessages.appendChild(welcomeScreen);
    welcomeScreen.style.display = "block";
    chatTitle.textContent = "New Chat";
}

function displayMessage(sender, message) {
    if (welcomeScreen.parentElement === chatMessages) {
        welcomeScreen.remove();
    }

    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message");

    const contentDiv = document.createElement("div");
    contentDiv.classList.add("message-content");

    const heading = document.createElement("h4");
    heading.textContent = sender === "user" ? "You" : "StudyBuddy";

    contentDiv.appendChild(heading);

    if (sender === "user") {
        messageDiv.classList.add("user-message");

        const paragraph = document.createElement("p");
        paragraph.textContent = message;

        contentDiv.appendChild(paragraph);

    } else {
        messageDiv.classList.add("bot-message");

        const avatar = document.createElement("div");
        avatar.classList.add("avatar");
        avatar.textContent = "🎓";

        if (
            typeof window.marked !== "undefined" &&
            typeof window.DOMPurify !== "undefined"
        ) {
            const formattedHTML = window.marked.parse(message);
            const safeHTML = window.DOMPurify.sanitize(formattedHTML);

            contentDiv.insertAdjacentHTML("beforeend", safeHTML);

        } else {
            const paragraph = document.createElement("p");
            paragraph.textContent = message;
            contentDiv.appendChild(paragraph);
        }

        messageDiv.appendChild(avatar);
    }

    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);

    scrollToBottom();
}

function displayLoading() {
    const loadingDiv = document.createElement("div");

    loadingDiv.id = "loadingMessage";
    loadingDiv.classList.add("message", "bot-message");

    const avatar = document.createElement("div");
    avatar.classList.add("avatar");
    avatar.textContent = "🎓";

    const content = document.createElement("div");
    content.classList.add("message-content");

    const heading = document.createElement("h4");
    heading.textContent = "StudyBuddy";

    const paragraph = document.createElement("p");
    paragraph.textContent = "Thinking about your question...";

    content.appendChild(heading);
    content.appendChild(paragraph);

    loadingDiv.appendChild(avatar);
    loadingDiv.appendChild(content);

    chatMessages.appendChild(loadingDiv);

    scrollToBottom();
}

function removeLoading() {
    const loading = document.getElementById("loadingMessage");

    if (loading) {
        loading.remove();
    }
}

async function loadChatHistory() {
    try {
        const data = await apiRequest("/api/chats");

        chatHistory.innerHTML = "";

        if (data.chats.length === 0) {
            chatHistory.innerHTML =
                '<p class="empty-history">Your conversations will appear here.</p>';
            return;
        }

        data.chats.forEach(chat => {
            const item = document.createElement("div");
            item.classList.add("history-item");

            if (chat.id === currentChatId) {
                item.classList.add("active");
            }

            const openButton = document.createElement("button");
            openButton.type = "button";
            openButton.classList.add("history-open-btn");

            const icon = document.createElement("span");
            icon.classList.add("history-icon");
            icon.textContent = "💬";

            const title = document.createElement("span");
            title.classList.add("history-title");
            title.textContent = chat.title;

            openButton.appendChild(icon);
            openButton.appendChild(title);

            openButton.addEventListener("click", () => {
                openChat(chat.id);
            });

            const deleteButton = document.createElement("button");
            deleteButton.type = "button";
            deleteButton.classList.add("delete-chat-btn");
            deleteButton.textContent = "×";
            deleteButton.title = "Delete conversation";
            deleteButton.setAttribute(
                "aria-label",
                "Delete " + chat.title
            );

            deleteButton.addEventListener("click", event => {
                event.stopPropagation();
                deleteChat(chat.id);
            });

            item.appendChild(openButton);
            item.appendChild(deleteButton);

            chatHistory.appendChild(item);
        });

    } catch (error) {
        console.error("Unable to load chat history:", error);

        chatHistory.innerHTML =
            '<p class="empty-history">Unable to load conversations.</p>';
    }
}

async function createNewChat() {
    try {
        const data = await apiRequest("/api/chats", {
            method: "POST",
            body: JSON.stringify({})
        });

        currentChatId = data.chat_id;

        displayWelcomeScreen();

        userInput.value = "";
        userInput.focus();

        await loadChatHistory();
        closeSidebar();

    } catch (error) {
        alert("Unable to create a new chat: " + error.message);
    }
}

async function openChat(chatId) {
    if (isSending) {
        return;
    }

    try {
        const data = await apiRequest(
            `/api/chats/${encodeURIComponent(chatId)}`
        );

        currentChatId = chatId;

        chatMessages.innerHTML = "";

        if (data.messages.length === 0) {
            displayWelcomeScreen();
        } else {
            data.messages.forEach(message => {
                displayMessage(
                    message.role === "user" ? "user" : "bot",
                    message.content
                );
            });
        }

        chatTitle.textContent = data.chat.title;

        await loadChatHistory();

        userInput.value = "";
        userInput.focus();

        closeSidebar();

    } catch (error) {
        alert("Unable to open conversation: " + error.message);
    }
}

async function deleteChat(chatId) {
    const confirmed = confirm(
        "Are you sure you want to delete this conversation?"
    );

    if (!confirmed) {
        return;
    }

    try {
        await apiRequest(
            `/api/chats/${encodeURIComponent(chatId)}`,
            {
                method: "DELETE"
            }
        );

        if (currentChatId === chatId) {
            currentChatId = null;
            displayWelcomeScreen();
        }

        await loadChatHistory();

    } catch (error) {
        alert("Unable to delete conversation: " + error.message);
    }
}

async function sendMessage() {
    const question = userInput.value.trim();

    if (!question || isSending) {
        return;
    }

    isSending = true;

    sendBtn.disabled = true;
    sendBtn.textContent = "...";

    try {
        if (!currentChatId) {
            const data = await apiRequest("/api/chats", {
                method: "POST",
                body: JSON.stringify({})
            });

            currentChatId = data.chat_id;
        }

        displayMessage("user", question);

        userInput.value = "";

        displayLoading();

        const data = await apiRequest("/chat", {
            method: "POST",
            body: JSON.stringify({
                message: question,
                chat_id: currentChatId
            })
        });

        removeLoading();

        displayMessage("bot", data.reply);

        chatTitle.textContent = data.title;

        await loadChatHistory();

    } catch (error) {
        removeLoading();

        displayMessage(
            "bot",
            "Sorry! " + error.message
        );

    } finally {
        isSending = false;

        sendBtn.disabled = false;
        sendBtn.textContent = "➤";

        userInput.focus();
    }
}

function closeSidebar() {
    sidebar.classList.remove("open");
    sidebarOverlay.classList.remove("visible");
}

function openSidebar() {
    sidebar.classList.add("open");
    sidebarOverlay.classList.add("visible");
}

newChatBtn.addEventListener("click", createNewChat);

sendBtn.addEventListener("click", sendMessage);

menuBtn.addEventListener("click", openSidebar);

closeSidebarBtn.addEventListener("click", closeSidebar);

sidebarOverlay.addEventListener("click", closeSidebar);

userInput.addEventListener("keydown", event => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});

userInput.addEventListener("input", () => {
    userInput.style.height = "auto";

    userInput.style.height =
        Math.min(userInput.scrollHeight, 160) + "px";
});

document.querySelectorAll(".suggestion").forEach(button => {
    button.addEventListener("click", () => {
        userInput.value = button.dataset.message;
        userInput.focus();
    });
});

async function initializeStudyBuddy() {
    await loadChatHistory();

    try {
        const data = await apiRequest("/api/chats");

        if (data.chats.length > 0) {
            await openChat(data.chats[0].id);
        } else {
            displayWelcomeScreen();
        }

    } catch (error) {
        console.error("StudyBuddy initialization failed:", error);
        displayWelcomeScreen();
    }
}

initializeStudyBuddy();
