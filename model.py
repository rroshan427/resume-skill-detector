import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("dataset/job_skills.csv")

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["skills"])
y = data["job_role"]

model = MultinomialNB()
model.fit(X, y)

def predict_role(skills_text):
    vec = vectorizer.transform([skills_text])
    return model.predict(vec)[0]
