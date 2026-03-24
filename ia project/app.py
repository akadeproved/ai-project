from flask import Flask, request, jsonify, send_from_directory, session
from flask_cors import CORS
from openai import OpenAI
import uuid

app = Flask(__name__, static_folder=".")
CORS(app)

app.secret_key = "sua_chave_secreta_aqui"  # substitua por uma chave secreta real

client = OpenAI(
    api_key="sua_chave_api_aqui",  # substitua por sua chave api real
    base_url="sua_url_base_aqui"  # substitua por sua url base real
)

historicos = {}


LIMITE_HISTORICO = 10


def get_user_id():
    if "user_id" not in session:
        session["user_id"] = str(uuid.uuid4())
    return session["user_id"]


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/chat", methods=["GET"])
def chat_page():
    return send_from_directory(".", "chat.html")


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.json
    mensagem = data.get("mensagem")

    if not mensagem:
        return jsonify({"erro": "Mensagem vazia"}), 400

    user_id = get_user_id()


    if user_id not in historicos:
        historicos[user_id] = []

    historico = historicos[user_id]

   
    historico.append({"role": "user", "content": mensagem})

    
    historico = historico[-LIMITE_HISTORICO:]

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=historico
        )

        resposta = response.choices[0].message.content

        
        historico.append({"role": "assistant", "content": resposta})

        
        historicos[user_id] = historico

        return jsonify({"resposta": resposta})

    except Exception as e:
        return jsonify({"erro": "Erro ao gerar resposta"}), 500


@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(".", filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)