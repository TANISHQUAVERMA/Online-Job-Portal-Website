import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_jobs(user_skills, job_df):
    job_df["combined"] = job_df["skills"] + " " + job_df["description"]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(job_df["combined"])
    user_vec = vectorizer.transform([user_skills])

    cosine_sim = cosine_similarity(user_vec, tfidf_matrix)

    job_df["score"] = cosine_sim[0]
    results = job_df.sort_values(by="score", ascending=False)

    return results.head(5)
