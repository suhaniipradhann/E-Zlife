async function sendMessage() {
    const message = document.getElementById("input").value;

    const responseBox = document.getElementById("response");
    responseBox.innerHTML = "Thinking...";

    const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
    });

    const data = await res.json();
    responseBox.innerHTML = data.answer;
}
