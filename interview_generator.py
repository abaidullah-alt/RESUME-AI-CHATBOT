questions={

"Data Analyst":[
"What is data cleaning?",
"Explain SQL JOIN",
"How do you handle missing data?",
"What is data visualization?"
],

"Software Developer":[
"What is OOP?",
"Explain REST API",
"What is version control?"
]

}

def generate_questions(role):

    return questions.get(role,["Tell me about yourself"])