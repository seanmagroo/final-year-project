from flask import Flask, request
from party_service import getLiveParty
from ai_connection import askAI


app = Flask(__name__)

@app.route("/party")
def get_party():
    return getLiveParty()

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data["question"]
    answer = askAI(question)
    return {"answer": answer}