const sendBtn = document.getElementById("sendBtn");
const userInput = document.getElementById("userInput");
const chatBox = document.getElementById("chatBox");

sendBtn.addEventListener("click", sendMessage);

userInput.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

document.addEventListener("click", function (event) {

    if (event.target.classList.contains("suggestion")) {

        userInput.value = event.target.innerText;

        sendMessage();
    }
});

async function sendMessage() {

    const message = userInput.value.trim();

    if (!message) return;

    addMessage(message, "user-msg");

    userInput.value = "";

    const loading = addMessage(
        "⏳ Campus Assistant sedang memproses pertanyaan...",
        "loading-msg"
    );

    try {

        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        loading.remove();

        if (!response.ok) {

            addMessage(
                "⚠️ " + (data.detail || "Terjadi kesalahan pada server."),
                "bot-msg"
            );

            return;
        }

        let finalAnswer = "";

        if (data.category) {
            finalAnswer += `📂 Kategori: ${data.category}\n\n`;
        }

        finalAnswer += data.answer;

        addMessage(finalAnswer, "bot-msg");

    } catch (error) {

        loading.remove();

        addMessage(
            "⚠️ Tidak dapat terhubung ke server.",
            "bot-msg"
        );

        console.error(error);
    }
}

function addMessage(text, className) {

    const message = document.createElement("div");

    message.classList.add("message");
    message.classList.add(className);

    message.style.whiteSpace = "pre-wrap";

    message.textContent = text;

    chatBox.appendChild(message);

    chatBox.scrollTop = chatBox.scrollHeight;

    return message;
}