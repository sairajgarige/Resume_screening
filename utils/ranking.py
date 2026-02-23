from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def rank_resumes_tfidf(resume_texts, job_description, filenames):
    """
    Rank resumes using TF-IDF and cosine similarity.
    Returns list of (filename, score, top_keywords) tuples, sorted by score descending.
    """
    if not resume_texts:
        return []

    # Combine job description with resumes
    documents = [job_description] + resume_texts

    # TF-IDF vectorization
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Cosine similarity between job desc and each resume
    job_vector = tfidf_matrix[0]
    resume_vectors = tfidf_matrix[1:]
    similarities = cosine_similarity(job_vector, resume_vectors).flatten()

    # Get feature names for keywords
    feature_names = vectorizer.get_feature_names_out()

    results = []
    for i, (text, score) in enumerate(zip(resume_texts, similarities)):
        # Get top keywords (words with highest TF-IDF in resume)
        resume_vector = resume_vectors[i].toarray().flatten()
        top_indices = np.argsort(resume_vector)[-10:][::-1]  # Top 10
        top_keywords = [feature_names[idx] for idx in top_indices if resume_vector[idx] > 0]

        results.append((filenames[i], score * 100, top_keywords))

    # Sort by score descending
    results.sort(key=lambda x: x[1], reverse=True)

    return results