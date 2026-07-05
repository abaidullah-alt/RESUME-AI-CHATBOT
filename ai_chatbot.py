from openai import OpenAI

client = OpenAI()

def ask_ai(question):

    prompt = f"""
    You are an expert AI career mentor.

    Help students with:
    - career advice
    - resume improvement
    - skill learning roadmap
    - interview preparation

    Question: {question}

    Provide clear helpful advice.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content