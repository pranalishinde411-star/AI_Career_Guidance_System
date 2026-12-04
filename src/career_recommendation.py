
import os
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def train_career_model(dataset_path, model_path):
    career_df = pd.read_csv(dataset_path)
    career_df = career_df.fillna("")

    career_df["profile_text"] = (
        career_df["required_skills"].astype(str) + " " +
        career_df["education"].astype(str) + " " +
        career_df["description"].astype(str)
    )

    vectorizer = TfidfVectorizer(stop_words="english")

    career_vectors = vectorizer.fit_transform(
        career_df["profile_text"]
    )

    model = {
        "vectorizer": vectorizer,
        "career_vectors": career_vectors,
        "career_df": career_df
    }

    os.makedirs(os.path.dirname(model_path), exist_ok=True)

    joblib.dump(model, model_path)

    return model


def recommend_careers(candidate_profile, model_path, top_n=5):
    model = joblib.load(model_path)

    vectorizer = model["vectorizer"]
    career_vectors = model["career_vectors"]
    career_df = model["career_df"]

    candidate_vector = vectorizer.transform(
        [candidate_profile]
    )

    scores = cosine_similarity(
        candidate_vector,
        career_vectors
    ).flatten()

    ranked_indices = scores.argsort()[::-1][:top_n]

    recommendations = career_df.iloc[ranked_indices][
        ["job_role", "required_skills", "description"]
    ].copy()

    recommendations["similarity_score"] = (
        scores[ranked_indices] * 100
    ).round(2)

    return recommendations.reset_index(drop=True)
