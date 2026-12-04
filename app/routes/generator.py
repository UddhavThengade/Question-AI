
from flask import Blueprint, request, render_template, send_file
from app.services.document_service import extract_text
from app.services.rag_service import split_text
from app.services.vector_service import (
    create_vector_store,
    search_relevant_content
)
from app.services.gemini_service import generate_question_paper
from app.services.pdf_service import create_question_paper_pdf

generator_bp = Blueprint("generator", __name__)


@generator_bp.route("/generate", methods=["POST"])
def generate():
    uploaded_file = request.files.get("study_material")

    if not uploaded_file or not uploaded_file.filename:
        return "Please upload a study material file.", 400

    filename = uploaded_file.filename

    try:
        text = extract_text(uploaded_file, filename)
        chunks = split_text(text)

        vector_store = create_vector_store(chunks)

        subject = request.form.get("subject", "General")
        total_marks = request.form.get("total_marks", "50")
        difficulty = request.form.get("difficulty", "Medium")
        question_type = request.form.get("question_type", "Mixed")

        query = f"Important concepts, definitions and topics in {subject}"

        relevant_content = search_relevant_content(
            vector_store,
            query
        )

        context = "\n\n".join(relevant_content)

        generated_paper = generate_question_paper(
            context,
            subject,
            total_marks,
            difficulty,
            question_type
        )

        return render_template(
            "result.html",
            question_paper=generated_paper
        )

    except Exception as error:
        return f"Question paper generation failed: {error}", 500


@generator_bp.route("/download-pdf", methods=["POST"])
def download_pdf():
    content = request.form.get("question_paper", "")

    if not content.strip():
        return "No question paper available.", 400

    pdf_buffer = create_question_paper_pdf(content)

    return send_file(
        pdf_buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="QuestionAI_Question_Paper.pdf"
    )
