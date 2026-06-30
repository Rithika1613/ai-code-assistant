from prompt_engine import *

from flask import Flask, render_template, request
from openai import OpenAI
from dotenv import load_dotenv
import os
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

load_dotenv()

app = Flask(__name__)
history = []

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def ask_ai(prompt):
    try:
        response = client.chat.completions.create(
            model="google/gemini-2.5-flash",
            max_tokens=1000,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"


@app.route("/")
def home():
    return render_template(
        "index.html",
        history=history
    )


@app.route("/process", methods=["POST"])
def process():

    task = request.form["task"]
    user_input = request.form["prompt"]

    if task == "Generate Code":
        prompt = generate_prompt(user_input)

    elif task == "Explain Code":
        prompt = explain_prompt(user_input)

    elif task == "Debug Code":
        prompt = debug_prompt(user_input)

    elif task == "Optimize Code":
        prompt = optimize_prompt(user_input)

    else:
        prompt = user_input

    result = ask_ai(prompt)

    history.append({
        "task": task,
        "prompt": user_input,
        "response": result
    })

    return render_template(
        "index.html",
        result=result,
        history=history
    )


if __name__ == "__main__":
    app.run(debug=True)