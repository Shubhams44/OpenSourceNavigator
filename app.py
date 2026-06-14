import streamlit as st
import pandas as pd

from github_api import fetch_repositories, fetch_user_profile
from recommender import recommend_projects, explain_match

st.set_page_config(page_title="Open Source Navigator", layout="wide")

# 🎨 UI Styling
st.markdown(
    """
    <style>
    .main { background-color: #0e1117; }

    .repo-card {
        background-color: #161b22;
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 15px;
        border: 1px solid #30363d;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 🚀 Header
st.title("🚀 Open Source Navigator")
st.write("AI-powered GitHub Project Recommender")

# Input
user_input = st.text_input("Enter your interests", "python machine learning")
username = st.text_input("GitHub Username (optional)")

if st.button("Recommend Projects"):

    df = fetch_repositories(user_input)
    results = recommend_projects(user_input, df)

    st.success("Recommendations Ready!")

    # 📊 Chart
    st.subheader("📊 Language Distribution")
    st.bar_chart(results["language"].value_counts())

    # 🏆 Results
    st.subheader("🏆 Top Recommendations")

    for _, row in results.iterrows():

        level = "🟢 Beginner"
        if row["stars"] > 50000:
            level = "🔥 Advanced"
        elif row["stars"] > 10000:
            level = "⚡ Intermediate"

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #0f172a, #1e293b);
                padding: 18px;
                border-radius: 12px;
                margin-bottom: 15px;
                border: 1px solid #334155;
            ">
                <h3 style="color:#60a5fa;">{row['name']}</h3>

                <p style="color:#cbd5e1;">Language: {row['language']}</p>
                <p style="color:#cbd5e1;">⭐ Stars: {row['stars']}</p>
                <p style="color:#cbd5e1;">🎯 Match Score: {round(row['match_score']*100,2)}%</p>
                <p style="color:#22c55e;">📌 Level: {level}</p>

                <a href="{row['url']}" target="_blank"
                   style="color:#38bdf8;">
                   🔗 Open Repository
                </a>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.info(explain_match(row, user_input))
        st.divider()

    # 👤 Profile
    if username:
        profile = fetch_user_profile(username)

        if profile:
            st.subheader("👤 GitHub Profile")
            st.write("Name:", profile.get("name"))
            st.write("Public Repos:", profile.get("public_repos"))
            st.write("Followers:", profile.get("followers"))
            st.write("Location:", profile.get("location"))