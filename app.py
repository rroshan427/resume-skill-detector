from flask import Flask, render_template, request
from resume_parser import extract_text, extract_skills
from model import predict_role

app = Flask(__name__)

skills_list = ["python","java","sql","machine learning","flask","html","css"]

@app.route("/", methods=["GET","POST"])
def index():
    result = None
    if request.method == "POST":
        file = request.files["resume"]
        file.save("resume.pdf")

        text = extract_text("resume.pdf")
        skills = extract_skills(text, skills_list)
        role = predict_role(" ".join(skills))

        result = {"skills": skills, "role": role}

    return render_template("index.html", result=result)

app.run(debug=True)
