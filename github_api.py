import requests
import pandas as pd


def fetch_repositories(query="machine learning", per_page=50):

    url = (
        f"https://api.github.com/search/repositories"
        f"?q={query}&sort=stars&order=desc&per_page={per_page}"
    )

    response = requests.get(url)

    if response.status_code != 200:
        print("GitHub API Error")
        return pd.DataFrame()

    data = response.json().get("items", [])

    repositories = []

    for repo in data:
        repositories.append({
            "name": repo.get("name", ""),
            "description": repo.get("description") or "",
            "language": repo.get("language") or "Unknown",
            "stars": repo.get("stargazers_count", 0),
            "forks": repo.get("forks_count", 0),
            "url": repo.get("html_url", "")
        })

    return pd.DataFrame(repositories)


def fetch_user_profile(username):
    """
    Optional feature (we will use later)
    """
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    return response.json()