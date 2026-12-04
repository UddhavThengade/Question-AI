
import time
from google import genai
from flask import current_app


def generate_question_paper(
    context,
    subject,
    total_marks,
    difficulty,
    question_type
):
    api_key = current_app.config.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing. Check your .env file.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an expert question paper generator.

Generate a question paper using ONLY the study material below.

Subject: {subject}
Total Marks: {total_marks}
Difficulty: {difficulty}
Question Type: {question_type}

Study Material:
{context}

Requirements:
1. Generate clear and relevant questions.
2. Distribute marks appropriately.
3. Include correct answers after the questions.
4. Do not invent facts outside the study material.
5. Make the output well organized.
6. Ensure the total marks equal {total_marks}.

Return the question paper in readable Markdown format.
"""

    models = [
        "gemini-3.5-flash-lite",
        "gemini-3.6-flash",
        "gemini-3.8-flash"
    ]

    for model in models:
        for attempt in range(2):
            try:
                print(f"Trying Gemini model: {model}")

                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                if response.text:
                    print(f"Question paper generated using {model}")
                    return response.text

                raise ValueError("Gemini returned an empty response.")

            except Exception as error:
                error_message = str(error)

                if "503" in error_message or "UNAVAILABLE" in error_message:
                    print(f"{model} is temporarily unavailable.")

                    if attempt == 0:
                        time.sleep(3)

                    continue

                raise

    raise RuntimeError(
        "All Gemini models are currently unavailable. "
        "Please try again after a few minutes."
    )
