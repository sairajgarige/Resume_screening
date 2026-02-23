from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load model once
model = SentenceTransformer('all-MiniLM-L6-v2')

def rank_resumes_bert(resume_texts, job_description, filenames):
    """
    Rank resumes using BERT embeddings and cosine similarity.
    Returns list of (filename, score, top_keywords) tuples, sorted by score descending.
    Note: For BERT, top_keywords are approximated by common words.
    """
    if not resume_texts:
        return []

    # Encode job description and resumes
    job_embedding = model.encode([job_description])[0]
    resume_embeddings = model.encode(resume_texts)

    # Cosine similarity
    similarities = cosine_similarity([job_embedding], resume_embeddings).flatten()

    results = []
    for i, (text, score) in enumerate(zip(resume_texts, similarities)):
        # For BERT, top keywords are not directly available, so we'll use a simple approach
        # Split text and get most frequent words (simplified)
        words = text.lower().split()
        word_freq = {}
        for word in words:
            word_freq[word] = word_freq.get(word, 0) + 1
        top_keywords = sorted(word_freq, key=word_freq.get, reverse=True)[:10]

        results.append((filenames[i], score * 100, top_keywords))

    # Sort by score descending
    results.sort(key=lambda x: x[1], reverse=True)

    return results