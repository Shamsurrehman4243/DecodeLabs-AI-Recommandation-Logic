# test.py

from recommender import TechRecommender

# Initialize system
recommender = TechRecommender("raw_skills.csv")

# Simulating dropdown input
print("Select 3 skills from the list below:")

available_skills = [
    "python", "sql", "machinelearning", "html", "css", "javascript",
    "react", "aws", "docker", "kubernetes", "linux", "java",
    "flutter", "android", "ios", "security", "networking"
]

print(available_skills)

# Take input
skill1 = input("Enter skill 1: ").lower()
skill2 = input("Enter skill 2: ").lower()
skill3 = input("Enter skill 3: ").lower()

user_skills = [skill1, skill2, skill3]

# Get recommendations
results = recommender.recommend(user_skills)

# Display results
print("\nTop Career Recommendations:\n")

for i, (role, score) in enumerate(results, start=1):
    print(f"{i}. {role} (Match Score: {score})")

# Validation FIRST
for skill in user_skills:
    if skill not in available_skills:
        print(f"⚠️ Warning: '{skill}' not in known skills list")

# Then recommendation
results = recommender.recommend(user_skills)