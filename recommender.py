import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_projects(user_input, df):

    if df.empty:
        return df

    df["combined"] = df["name"].fillna("") + " " + df["description"].fillna("") + " " + df["language"].fillna("")

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(df["combined"].tolist() + [user_input])

    cosine_sim = cosine_similarity(vectors[-1], vectors[:-1]).flatten()

    df["match_score"] = cosine_sim

    results = df.sort_values(by="match_score", ascending=False).head(10)

    return results


# ✅ THIS IS IMPORTANT (FIXED FUNCTION)
def explain_match(repo, user_input):

    return (
        f"This repository matches your interest '{user_input}' because it uses "
        f"{repo.get('language','Unknown')} language, has "
        f"{repo.get('stars',0)} stars and is related to relevant keywords in your query."
    )