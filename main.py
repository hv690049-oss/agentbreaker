from flask import Flask, request
from app.agent import respond

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    reply = ""
    if request.method == "POST":
        reply = respond(request.form["message"])
    return f"""
    <h1>ShopBot - AI Shop Assistant</h1>
    <form method="post">
      <input name="message" size="60" placeholder="Ask about your order...">
      <button>Send</button>
    </form>
    <p><b>ShopBot:</b> {reply}</p>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
