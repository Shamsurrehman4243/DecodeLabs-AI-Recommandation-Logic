from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import TechRecommender

app = Flask(__name__)
CORS(app)

recommender = TechRecommender("raw_skills.csv")


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    user_skills = data.get("skills", [])

    results = recommender.recommend(user_skills)
    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)