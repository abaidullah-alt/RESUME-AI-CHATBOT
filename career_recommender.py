career_paths={

"Data Analyst":[
"python","sql","excel","power bi"
],

"Data Scientist":[
"python","machine learning","statistics"
],

"AI Engineer":[
"python","deep learning"
],

"Software Developer":[
"java","python","git"
]

}

def recommend_careers(user_skills):

    results=[]

    for career,skills in career_paths.items():

        match=len(set(user_skills)&set(skills))

        if match>=2:
            results.append(career)

    return results