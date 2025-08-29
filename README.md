# Clause AI 🧠

A lightweight Flask + HuggingFace project for text summarization using **DistilBART**.  
This project runs locally with GPU/CPU support and low VRAM usage (8-bit quantization).

---

## 🚀 Features
- Summarizes long text into concise summaries
- Runs on CPU or GPU (4GB+ VRAM recommended)
- Uses HuggingFace `transformers`
- Flask backend with JSON API

---

## 📂 Project Structure

clause-ai-project/
│── app.py # Flask server
│── requirements.txt # Dependencies
│── templates/
│ └── index.html # Frontend (simple UI)
│── static/ # (optional CSS/JS/images)
│── README.md # Instructions


---

## ⚙️ Installation

Clone the repository:
```bash
git clone https://github.com/abdulraheem786555/claus.git
cd claus

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows

Install dependencies:

pip install -r requirements.txt

▶️ Run the App

Start the Flask server:

python app.py

It will run at:

http://127.0.0.1:5000

📡 API Endpoint

POST /summarize
Content-Type: application/json
Example Request:

{
  "text": "Your long input text here..."
}

Example Response:

{
  "summary": "This is the summarized text."
}

🖥️ Requirements

    Python 3.8+

    Flask

    Transformers (HuggingFace)

    Accelerate + bitsandbytes (for GPU/8-bit inference)

🔮 Future Improvements

    Add authentication

    Deploy to cloud (Heroku, Render, etc.)

    Support for multiple summarization models

    Frontend improvements

👨‍💻 Author

Mohammed Abdul Raheem
Founder of Medusa Telangana
🚀 Dark Web Analyst | Cybersecurity Researcher

GitHub: abdulraheem786555

Instagram: @abdul.raheem09
⭐ If you like this project, don’t forget to star the repo!


---

👉 Do you also want me to **generate a `requirements.txt`** for you right now so you can push it along with this README?

