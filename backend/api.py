from flask import Flask
from party_service import getLiveParty

app = Flask(__name__)

@app.route("/party")
def get_party():
    return getLiveParty()