import os
import fitz
import json

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_text(pdf_path):
    """
    Extract text from uploaded PDF.
    """

    document = fitz.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text


def generate_study_guide(notes):

    # Limit input size
    notes = notes[:25000]

    prompt = f"""
You are an expert university professor.

A student has uploaded lecture notes.

Create a COMPLETE study guide.

Return ONLY valid JSON.

JSON Structure:

{{
  "summary": "",

  "keyConcepts": [],

  "flashcards":[
    {{
      "question":"",
      "answer":""
    }}
  ],

  "mcqs":[
    {{
      "question":"",
      "options":["","","",""],
      "answer":""
    }}
  ],

  "vivaQuestions":[],

  "mindMap":"",

  "revision":[],

  "importantTopics":[]
}}

Rules:

- Summary: around 200 words
- 8 key concepts
- 10 flashcards
- 10 MCQs
- 10 viva questions
- 1 text mind map
- 10 revision points
- 10 important exam topics

Use ONLY the lecture notes.

Lecture Notes:

{notes}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        response_format={"type": "json_object"}
    )

    text = response.choices[0].message.content

    return json.loads(text)