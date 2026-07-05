from flask import Flask, render_template, request
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from ats_checker import ats_score
from career_recommender import recommend_careers
from interview_generator import generate_questions
from ai_chatbot import ask_ai

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    result=None
    careers=None
    ats=None
    questions=None

    if request.method=="POST":

        file=request.files["resume"]
        job_desc=request.form["jobdesc"]

        resume_text=extract_resume_text(file)

        skills,missing,score=extract_skills(resume_text)

        ats=ats_score(resume_text,job_desc)

        careers=recommend_careers(skills)

        questions=generate_questions("Data Analyst")

        result={
        "score":score,
        "skills":skills,
        "missing":missing
        }

    return render_template(
        "index.html",
        result=result,
        careers=careers,
        ats=ats,
        questions=questions
    )
@app.route("/chatbot")
def chatbot():
    return render_template("chatbotup.html")
@app.route("/chatbot", methods=["GET","POST"])
def chatbot():

    answer=None

    if request.method=="POST":

        question=request.form["question"]

        answer=ask_ai(question)

    return render_template("chatbot.html",answer=answer)


if __name__=="__main__":
    app.run(debug=True)