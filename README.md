# AI-Powered Resume Screening System

A web-based application that uses machine learning to screen and rank resumes against job descriptions. Built with Python, Flask, and advanced NLP techniques.

## 🚀 Features

- **Multiple PDF Upload**: Upload multiple resume PDFs simultaneously
- **Intelligent Text Extraction**: Extract text from PDF resumes using pdfplumber
- **Advanced Text Preprocessing**: Clean and normalize text data
- **Dual Ranking Methods**:
  - TF-IDF + Cosine Similarity (fast, traditional)
  - BERT Embeddings + Cosine Similarity (advanced, semantic)
- **Smart Ranking**: Calculate similarity scores between resumes and job descriptions
- **Results Visualization**: Display ranked candidates with scores and top keywords
- **Database Integration**: Store screening results in MySQL database
- **Responsive UI**: Clean Bootstrap-based interface
- **Error Handling**: Graceful handling of corrupted files and edge cases

## 🛠 Tech Stack

- **Backend**: Python 3.10+, Flask
- **Frontend**: HTML, Bootstrap 5
- **ML/NLP**: scikit-learn, sentence-transformers, NLTK
- **PDF Processing**: pdfplumber
- **Database**: MySQL
- **Deployment**: Ready for production deployment

## 📋 Prerequisites

- Python 3.10 or higher
- MySQL Server
- pip (Python package manager)

## 🔧 Installation

1. **Clone or download the project**:
   ```bash
   cd e:\resume_screening
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL Database**:
   - Create a new database called `resume_screening`
   - Run the SQL script in `setup.sql`:
     ```sql
     CREATE DATABASE IF NOT EXISTS resume_screening;
     USE resume_screening;
     CREATE TABLE candidates (
         id INT PRIMARY KEY AUTO_INCREMENT,
         filename VARCHAR(255) NOT NULL,
         score FLOAT NOT NULL,
         rank INT NOT NULL,
         method VARCHAR(50) NOT NULL,
         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
     );
     ```

4. **Configure Database Connection**:
   Edit `app.py` and update the `DB_CONFIG` dictionary with your MySQL credentials:
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'user': 'your_username',
       'password': 'your_password',
       'database': 'resume_screening'
   }
   ```

## 🚀 Running the Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## 📖 Usage

### Screening Resumes

1. **Upload Resumes**: Click "Choose Files" and select multiple PDF resume files
2. **Enter Job Description**: Paste or type the job description in the text area
3. **Select Ranking Method**:
   - **TF-IDF**: Fast, keyword-based matching
   - **BERT**: Advanced semantic understanding
4. **Screen Resumes**: Click "Screen Resumes" to process and rank candidates

### Viewing Results

The results page displays:
- **Rank**: Position based on similarity score
- **Filename**: Original resume filename
- **Similarity Score**: Percentage match (0-100%)
- **Top Keywords**: Most relevant terms from the resume

## 🏗 Project Structure

```
resume_screening/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── setup.sql                       # MySQL database setup
├── uploads/                        # Temporary storage for uploaded PDFs
├── templates/
│   ├── index.html                  # Main upload page
│   └── results.html                # Results display page
└── utils/
    ├── pdf_extractor.py            # PDF text extraction utilities
    ├── preprocessing.py            # Text preprocessing functions
    ├── ranking.py                  # TF-IDF ranking algorithm
    └── bert_ranking.py             # BERT-based ranking algorithm
```

## 🔍 How It Works

1. **File Upload**: Multiple PDF files are uploaded and stored temporarily
2. **Text Extraction**: pdfplumber extracts text from each PDF
3. **Preprocessing**: Text is cleaned, tokenized, and normalized
4. **Vectorization**: 
   - TF-IDF: Converts text to numerical vectors using term frequency
   - BERT: Uses transformer model for semantic embeddings
5. **Similarity Calculation**: Cosine similarity measures match between job description and resumes
6. **Ranking**: Candidates are sorted by similarity score
7. **Storage**: Results are saved to MySQL database
8. **Display**: Ranked results shown in web interface

## 🧪 Testing

### Sample Job Description
```
We are looking for a Python Developer with experience in Flask, machine learning, and database management.
The ideal candidate should have strong skills in Python programming, web development, and data processing.
Experience with scikit-learn, NLTK, and MySQL is a plus.
Responsibilities include building web applications, implementing ML models, and managing databases.
```

### Test Files
Upload PDF resumes containing relevant keywords like:
- Python, Flask, machine learning
- scikit-learn, NLTK, MySQL
- web development, data processing

## 🐛 Troubleshooting

### Common Issues

1. **MySQL Connection Error**:
   - Verify MySQL server is running
   - Check database credentials in `app.py`
   - Ensure database and table exist

2. **PDF Extraction Fails**:
   - Ensure PDFs are not password-protected
   - Check if PDFs contain selectable text (not images)

3. **NLTK Data Error**:
   - The app automatically downloads required NLTK data
   - If issues persist, manually download: `python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"`

4. **Memory Issues with BERT**:
   - BERT method requires more RAM
   - Use TF-IDF for large batches of resumes

### Logs
Check console output for error messages and debugging information.

## 🔒 Security Considerations

- File uploads are limited to 16MB total
- Only PDF files are accepted
- Uploaded files are stored temporarily and cleaned up
- No sensitive data is logged

## 🚀 Deployment

For production deployment:

1. **Use a WSGI server** (e.g., Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn -w 4 app:app
   ```

2. **Configure environment variables** for database credentials

3. **Use a reverse proxy** (e.g., Nginx) for static files and SSL

4. **Set up proper logging** and monitoring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues or questions:
- Check the troubleshooting section
- Review the code comments
- Open an issue on GitHub

---

Built with ❤️ using Python, Flask, and Machine Learning</content>
<parameter name="filePath">e:\resume_screening\README.md