# AI Tech Stack Recommender

A simple AI-based recommendation system that suggests career roles based on user skills using TF-IDF and Cosine Similarity.

## Project Overview

This project is built as part of an Artificial Intelligence training program.  
The goal is to design a recommendation system that maps user skills to relevant tech roles.

Instead of using complex machine learning models, this project focuses on core AI concepts like:
- Content-based filtering
- Feature extraction (TF-IDF)
- Similarity measurement (Cosine Similarity)

## How It Works

1. The user selects three skills from the interface.
2. These skills are converted into a numerical vector using TF-IDF.
3. Each role in the dataset is also represented as a vector.
4. Cosine similarity is calculated between the user vector and all role vectors.
5. The system returns the top matching roles.

## Features

- Skill-based recommendation system
- TF-IDF vectorization
- Cosine similarity scoring
- Matched skills explanation (Explainable AI)
- Clean web interface (HTML, CSS, JavaScript)
- Flask backend API

## Tech Stack

- Python
- Flask
- Pandas
- Scikit-learn
- HTML / CSS / JavaScript


## How to Run

1. Install dependencies:
pip install flask flask-cors pandas scikit-learn


2. Start the backend server: 
python app.py


3. Start the frontend server:
python -m http.server 8000


4. Open in browser:
http://localhost:8000



## Example Input
python
aws
docker


## Example Output

- DevOps Engineer (high match)
- Cloud Engineer
- Machine Learning Engineer

## Learning Outcome

This project helped in understanding:
- How recommendation systems work
- Difference between simple logic and AI-based similarity
- Importance of data representation (vectors)
- Building full-stack AI applications

## Future Improvements

- Better UI design
- More skills and roles in dataset
- Deployment (online hosting)
- User profile saving

## Author

Shams Ur Rehman