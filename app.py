from flask import Flask, render_template, request, jsonify
from chatbot import quickmine_reply
import webbrowser
import threading

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    history = request.json["history"]
    response = quickmine_reply(history)
    return jsonify({"reply": response})

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1.25, open_browser).start()
    app.run(debug=True)