![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![ML](https://img.shields.io/badge/ML-TF--IDF-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

# 🚀 Open Source Navigator

An AI-powered GitHub Project Recommender that suggests relevant open-source repositories based on user interests using Machine Learning (TF-IDF + Cosine Similarity).

---

## 📌 Features

- 🔍 Search GitHub repositories based on interests
- 🤖 AI-based recommendation system (TF-IDF + Cosine Similarity)
- 📊 Language distribution visualization
- ⭐ Smart ranking based on relevance + stars
- 📌 Difficulty level detection (Beginner / Intermediate / Advanced)
- 👤 Optional GitHub profile lookup
- 💡 Explanation for each recommendation

---

## 🧠 How It Works

1. User enters interests (e.g. `python machine learning`)
2. GitHub API fetches top repositories
3. ML model converts text into vectors using TF-IDF
4. Cosine similarity calculates match score
5. Results are ranked and displayed in Streamlit UI

---

## 🛠️ Tech Stack

- Python 🐍
- Streamlit 🎨
- Pandas 📊
- Scikit-learn 🤖
- GitHub API 🌐

---

## 📂 Project Structure

OpenSourceNavigator/
│
├── app.py
├── github_api.py
├── recommender.py
├── __pycache__/   (ignored)
└── README.md

---

## 🚀 How to Run

### 1. Install dependencies

pip install streamlit pandas scikit-learn requests

---

### 2. Run the app

streamlit run app.py

---


## 💡 Future Improvements

- User login system (GitHub OAuth)
- Better hybrid ranking model (stars + ML score)
- Filters (language, stars, difficulty)
- Save favorite repositories
- Deployment on Streamlit Cloud

---

## 👨‍💻 Author

Shubham Sharma  
B.Tech CSE Student  
Open Source & AI Enthusiast

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub