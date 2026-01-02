import os
import flask
from flask import Flask, request, render_template, redirect, url_for
from dotenv import load_dotenv
from groq import Groq  # Assuming Groq; change to 'import openai' if using OpenAI

app = Flask(__name__, template_folder='templates')

# Load environment variables
load_dotenv()

# Folder to store uploaded files
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Initialize Groq client (replace with OpenAI if needed)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))  # Ensure this key is in .env


# Function to summarize the Python code
def summarize_code(file_content):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Confirm this model is supported by Groq
        messages=[
            {"role": "system", "content": "Summarize the following Python code."},
            {"role": "user", "content": file_content}
        ]
    )
    summary = response.choices[0].message.content
    return summary


# Home route
@app.route('/')
def index():
    return render_template('index.html')


# File upload route
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)
    if file and file.filename.endswith('.py'):
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)

        # Read the content of the Python file
        with open(file_path, 'r') as f:
            file_content = f.read()

        # Generate the summary
        summary = summarize_code(file_content)

        return render_template('summary.html', summary=summary, file_content=file_content)

    return 'Please upload a valid Python file (.py)'


# Main function to run the app
if __name__ == '__main__':
    app.run(debug=False)