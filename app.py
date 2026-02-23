from flask import Flask, request, render_template, redirect, url_for
import os
import shutil
from werkzeug.utils import secure_filename
import mysql.connector
from utils.pdf_extractor import extract_text_from_pdf
from utils.preprocessing import preprocess_text
from utils.ranking import rank_resumes_tfidf
from utils.bert_ranking import rank_resumes_bert

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# MySQL Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Change to your MySQL username
    'password': 'password',  # Change to your MySQL password
    'database': 'resume_screening'
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def save_results_to_db(results, method):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        for rank, (filename, score, keywords) in enumerate(results, 1):
            cursor.execute(
                "INSERT INTO candidates (filename, score, rank, method) VALUES (%s, %s, %s, %s)",
                (filename, score, rank, method)
            )
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error saving to database: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    if 'files' not in request.files:
        return redirect(request.url)

    files = request.files.getlist('files')
    job_description = request.form.get('job_description', '')
    method = request.form.get('method', 'tfidf')

    if not files or not job_description:
        return render_template('index.html', error="Please upload files and provide job description.")

    # Clear uploads folder
    if os.path.exists(UPLOAD_FOLDER):
        shutil.rmtree(UPLOAD_FOLDER)
    os.makedirs(UPLOAD_FOLDER)

    resume_texts = []
    filenames = []

    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            filenames.append(filename)

            # Extract text
            text = extract_text_from_pdf(filepath)
            if text:
                resume_texts.append(text)

    if not resume_texts:
        return render_template('index.html', error="No valid resumes found.")

    # Preprocess job description
    job_tokens = preprocess_text(job_description)
    job_text = ' '.join(job_tokens)

    # Rank resumes
    if method == 'bert':
        results = rank_resumes_bert(resume_texts, job_text, filenames)
    else:
        results = rank_resumes_tfidf(resume_texts, job_text, filenames)

    # Save to database
    save_results_to_db(results, method)

    return render_template('results.html', results=results, method=method)

if __name__ == '__main__':
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(debug=True)