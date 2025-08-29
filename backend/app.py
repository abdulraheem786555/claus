from flask import Flask, request, jsonify, render_template
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

app = Flask(__name__)

# --- Choose Model (lightweight for low VRAM) ---
model_name = "sshleifer/distilbart-cnn-6-6"

# --- Load Tokenizer + Model in 8-bit to save GPU VRAM ---
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(
    model_name,
    device_map="auto",       # use GPU if available
    load_in_8bit=True        # reduce VRAM usage
)

# --- Create Summarization Pipeline ---
summarizer = pipeline("summarization", model=model, tokenizer=tokenizer)


@app.route("/")
def home():
    return render_template("index.html")


# --- Chat Endpoint ---
@app.route("/chat", methods=["POST"])
def chat():
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()

    user_message = data.get("message", "")

    if not user_message.strip():
        return jsonify({"error": "No message provided"}), 400

    # Use summarizer to generate a short response (like chatbot)
    result = summarizer(
        user_message,
        max_length=60,
        min_length=10,
        do_sample=False
    )
    response_text = result[0]['summary_text']
    return jsonify({"response": response_text})


# --- Summarize Endpoint ---
@app.route("/summarize", methods=["POST"])
def summarize():
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()

    text = data.get("text", "")

    if not text.strip():
        return jsonify({"error": "No text provided"}), 400

    result = summarizer(
        text,
        max_length=130,
        min_length=30,
        do_sample=False
    )
    return jsonify({"summary": result[0]['summary_text']})


if __name__ == "__main__":
    app.run(debug=True)

