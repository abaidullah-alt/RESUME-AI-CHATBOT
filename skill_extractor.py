skills_db = [
"python","sql","machine learning",
"excel","power bi","tableau",
"statistics","data analysis",
"deep learning","java","git"
]

def extract_skills(text):

    text=text.lower()

    detected=[]

    for skill in skills_db:
        if skill in text:
            detected.append(skill)

    missing=list(set(skills_db)-set(detected))

    score=min(len(detected)*10,100)

    return detected,missing,score