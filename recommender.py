import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TechRecommender:

    def __init__(self, file_path):
        self.skill_map = {
            "ml": "machinelearning",
            "machine learning": "machinelearning",
            "ai": "machinelearning",
            "js": "javascript",
            "node": "nodejs",
            "cloud computing": "cloud",
            "k8s": "kubernetes"
        }

        self.df = pd.read_csv(file_path)
        self.df['Skills'] = self.df['Skills'].str.lower()

        self.vectorizer = TfidfVectorizer(
            token_pattern=r"(?u)\b\w+\b"
        )

        self.skill_matrix = self.vectorizer.fit_transform(self.df['Skills'])

    def normalize_skills(self, skills):
        return [
            self.skill_map.get(skill.lower().strip(), skill.lower().strip())
            for skill in skills
        ]

    def recommend(self, user_skills, top_n=3):
        user_skills = self.normalize_skills(user_skills)
        user_input = " ".join(user_skills)

        user_vector = self.vectorizer.transform([user_input])

        if user_vector.sum() == 0:
            return [{
                "role": "No match found",
                "score": 0,
                "matched_skills": []
            }]

        scores = cosine_similarity(user_vector, self.skill_matrix).flatten()
        top_indices = scores.argsort()[::-1][:top_n]

        results = []

        for idx in top_indices:
            role = self.df.iloc[idx]['Role']
            role_skills = self.df.iloc[idx]['Skills'].split()

            matched = [s for s in user_skills if s in role_skills]

            results.append({
                "role": role,
                "score": round(scores[idx], 3),
                "matched_skills": matched
            })

        return results