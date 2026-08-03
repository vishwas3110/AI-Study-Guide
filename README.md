# AI Study Guide Generator

A Flask-based web application that turns uploaded lecture notes or PDF documents into a smart study guide using AI. The app extracts text from a PDF, sends it to a language model, and returns a structured study package with a summary, key concepts, flashcards, MCQs, viva questions, a mind map, revision points, and important exam topics.

## Features

- Upload a PDF file from the browser
- Extract text from the uploaded document
- Generate an AI-powered study guide
- Display:
  - Summary
  - Key concepts
  - Flashcards
  - Multiple-choice questions
  - Viva questions
  - Mind map
  - Quick revision points
  - Important exam topics

## Tech Stack

- Python
- Flask
- PyMuPDF (fitz)
- Groq API
- Python-dotenv
- Bootstrap for the frontend

## Project Structure

```text
AI-STUDY-GUIDE/
├── app.py
├── requirements.txt
├── schema.py
├── utils.py
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   └── result.html
└── uploads/
```

## Installation

1. Clone or open the project folder.
2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

## Environment Setup

Create a file named `.env` in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

## Run the Application

Start the Flask app:

```bash
python app.py
```

Then open your browser and visit:

```text
http://127.0.0.1:5000/
```

## How It Works

1. The user uploads a PDF file.
2. The app saves the file in the uploads folder.
3. Text is extracted from the PDF.
4. The extracted notes are sent to the AI model.
5. A structured study guide is returned and displayed in the browser.

## Notes

- The app expects a valid PDF file.
- The generated content depends on the quality of the uploaded notes.
- Make sure your Groq API key is valid and available in the `.env` file.

## Example Use Case

This project is useful for:

- Students preparing for exams
- Quick revision of lecture materials
- Generating practice questions from notes
- Creating study summaries from uploaded PDFs

## Screenshots

Here are some screenshots of the application:

![Homepage](images/Screenshot%202026-08-03%20182507.png)

![Upload and Generate](images/Screenshot%202026-08-03%20182355.png)

![Study Guide Output](images/Screenshot%202026-08-03%20182426.png)

![Flashcards and MCQs](images/Screenshot%202026-08-03%20182441.png)

![Revision and Important Topics](images/Screenshot%202026-08-03%20182454.png)