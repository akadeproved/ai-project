async function enviar() {
    const input = document.getElementById("input");
    const chat = document.getElementById("chat");

    const mensagem = input.value;

    chat.innerHTML += "<p><b>Você:</b> " + mensagem + "</p>";

    const resposta = await fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ mensagem: mensagem })
    });

    const dados = await resposta.json();

    chat.innerHTML += "<p><b>IA:</b> " + dados.resposta + "</p>";

    input.value = "";
}