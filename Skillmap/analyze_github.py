import requests

def analyze_github_profile(username):
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)
    repos = response.json()

    # אם המשתמש לא קיים
    if not isinstance(repos, list):
        return {"שגיאה": "שם המשתמש לא נמצא"}

    # ניתוח בסיסי
    total_repos = len(repos)
    total_stars = sum(repo.get("stargazers_count", 0) for repo in repos)

    # ספירת שפות
    languages = {}
    for repo in repos:
        lang = repo.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1

    # --- ניתוח חוזקות לפי תחום ---
    def map_skills_to_domains(languages):
        domains = {
            "Data Science": ["Python", "R", "Jupyter Notebook"],
            "Web Development": ["HTML", "CSS", "JavaScript", "TypeScript"],
            "Backend": ["Java", "C#", "Go", "Node.js"],
            "AI & ML": ["Python", "TensorFlow", "PyTorch"],
            "DevOps": ["Docker", "YAML", "Shell"]
        }
        domain_strength = {d: 0 for d in domains}
        for lang, count in languages.items():
            for domain, langs in domains.items():
                if lang in langs:
                    domain_strength[domain] += count
        return {k: v for k, v in domain_strength.items() if v > 0}

    domain_map = map_skills_to_domains(languages)

    # תובנות כלליות
    insights = []
    if total_repos < 5:
        insights.append("הפרופיל שלך בתחילת דרכו — המשיכי ליצור ולשתף קוד!")
    if "Python" in languages:
        insights.append("נראה שיש לך בסיס מצוין ב-Python 👏")
    if "Jupyter Notebook" in languages:
        insights.append("את מתמחה בעבודה עם ניתוחי נתונים ו-Data Science 📊")

    return {
        "שם משתמש": username,
        "כמות ריפוזיטוריז": total_repos,
        "ממוצע כוכבים": round(total_stars / total_repos, 2) if total_repos > 0 else 0,
        "שפות עיקריות": languages,
        "מפת חוזקות": domain_map,
        "תובנות": insights
    }
