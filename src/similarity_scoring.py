from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(job_description_text, resume_texts_dict):
    filenames = list(resume_texts_dict.keys())
    if not filenames:
        return []

    documents = [job_description_text] + [resume_texts_dict[f] for f in filenames]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    jd_vector = tfidf_matrix[0:1]
    resume_vectors = tfidf_matrix[1:]

    scores = cosine_similarity(jd_vector, resume_vectors).flatten()

    ranked = sorted(zip(filenames, scores), key=lambda x: x[1], reverse=True)
    return ranked