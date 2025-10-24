from flask import Flask, request, render_template
from src.qa_system.qa_system import QASystem
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set up the template directory
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
template_dir = os.path.join(project_root, 'templates')

# Initialize Flask
app = Flask(__name__, template_folder=template_dir)

# Initialize QASystem with API key
api_key = os.getenv('DATA_GOV_IN_API_KEY')
qa_system = QASystem(api_key)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        question = request.form.get("question")
        if question:
            answer = qa_system.answer_question(question)
            return render_template("answer.html", answer=answer)
    return render_template("ask.html")

if __name__ == "__main__":
    app.run(debug=True)
