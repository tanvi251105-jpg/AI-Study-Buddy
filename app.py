from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Paste your Gemini API key below
genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.json["question"]

    response = model.generate_content(
    "Answer briefly in 3-4 lines: " + question
)

    return jsonify({"answer": response.text})

if __name__ == "__main__":
    app.run(debug=True)