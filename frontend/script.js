async function sendMessage() {
    let input = document.getElementById("userInput");
    let message = input.value;
    let messages = document.getElementById("messages");

    //user msg
    messages.innerHTML += `
    <div class="user">
        <b>You:</b> ${message}
    </div>
    `;

    messages.scrollTop = messages.scrollHeight;
    input.value = "";

    let typingDiv = document.createElement("div");
    typingDiv.className = "bot";
    typingDiv.id = "typing";
    typingDiv.innerHTML = "<b>Bot:</b> Typing...";
    messages.appendChild(typingDiv);

    
    
    let response = await fetch("https://tabassum-aichatbot-backend.onrender.com/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            userId: "tabassum",
            message: message
        })
    });

    let data = await response.json();
    let botDiv =
    document.createElement("div");

    botDiv.className = "bot";

    messages.appendChild(botDiv);

    typingDiv.remove();
    await typeText(
        botDiv,
        data.reply
    );
    
    messages.scrollTop = messages.scrollHeight;
}

document.getElementById("userInput").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});



async function clearChat(){

    let response = await fetch("https://tabassum-aichatbot-backend.onrender.com/clear/${userId}",
        {
            method: "DELETE"
        }
    );

    let data = await response.json();

    document.getElementById("messages").innerHTML = "";

    alert(data.message);
}

async function typeText(element, text) {

    element.innerHTML = "<b>Bot:</b> ";

    for(let i = 0; i < text.length; i++){

        element.innerHTML += text[i];

        await new Promise(resolve =>
            setTimeout(resolve, 20)
        );
    }
}