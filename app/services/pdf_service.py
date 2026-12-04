
from io import BytesIO
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
    KeepTogether
)
from xml.sax.saxutils import escape


PINK = colors.HexColor("#EC4899")
DARK_PINK = colors.HexColor("#831843")
LIGHT_PINK = colors.HexColor("#FCE7F3")
TEXT = colors.HexColor("#403044")
MUTED = colors.HexColor("#887889")


def markdown_to_reportlab(line):
    """Convert basic Markdown formatting into ReportLab-safe HTML."""

    line = escape(line)

    # Bold text
    line = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", line)

    # Italic text
    line = re.sub(r"\*(.*?)\*", r"<i>\1</i>", line)

    # Inline code
    line = re.sub(r"`(.*?)`", r'<font name="Courier">\1</font>', line)

    return line


def create_question_paper_pdf(content):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=23 * mm,
        bottomMargin=22 * mm,
        title="QuestionAI - Question Paper",
        author="QuestionAI"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "PaperTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=21,
        leading=27,
        textColor=DARK_PINK,
        alignment=TA_CENTER,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=9,
        textColor=MUTED,
        alignment=TA_CENTER,
        spaceAfter=18
    )

    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=18,
        textColor=DARK_PINK,
        backColor=LIGHT_PINK,
        borderPadding=9,
        spaceBefore=18,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "QuestionHeading",
        parent=styles["Heading3"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=15,
        textColor=DARK_PINK,
        spaceBefore=10,
        spaceAfter=5
    )

    body_style = ParagraphStyle(
        "PaperBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=15,
        textColor=TEXT,
        spaceAfter=7
    )

    answer_style = ParagraphStyle(
        "AnswerHeading",
        parent=heading_style,
        textColor=PINK
    )

    story = []

    # PDF title
    story.append(Spacer(1, 8 * mm))

    story.append(
        Paragraph(
            "QUESTION<span color='#EC4899'>AI</span>",
            title_style
        )
    )

    story.append(
        Paragraph(
            "AI-POWERED QUESTION PAPER GENERATOR",
            subtitle_style
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=2,
            color=PINK,
            spaceAfter=16
        )
    )

    # Question paper content
    for raw_line in content.splitlines():

        line = raw_line.strip()

        if not line:
            story.append(Spacer(1, 4))
            continue

        # Markdown horizontal line
        if line == "---":
            story.append(
                HRFlowable(
                    width="100%",
                    thickness=0.7,
                    color=LIGHT_PINK,
                    spaceBefore=8,
                    spaceAfter=8
                )
            )
            continue

        # Markdown headings
        if line.startswith("# "):
            story.append(
                Paragraph(
                    markdown_to_reportlab(line[2:]),
                    title_style
                )
            )

        elif line.startswith("## "):
            story.append(
                Paragraph(
                    markdown_to_reportlab(line[3:]),
                    section_style
                )
            )

        elif line.startswith("### "):
            story.append(
                Paragraph(
                    markdown_to_reportlab(line[4:]),
                    heading_style
                )
            )

        # Questions and answers
        elif re.match(r"^\*\*Q\d+\.", line) or re.match(r"^\*\*Q\d+", line):
            story.append(
                Paragraph(
                    markdown_to_reportlab(line),
                    heading_style
                )
            )

        elif "Answer:" in line or line.startswith("**Answer"):
            story.append(
                Paragraph(
                    markdown_to_reportlab(line),
                    answer_style
                )
            )

        # Bullet points
        elif line.startswith("- ") or line.startswith("* "):
            bullet_text = markdown_to_reportlab(line[2:])

            story.append(
                Paragraph(
                    "&#8226;&nbsp;&nbsp;" + bullet_text,
                    body_style
                )
            )

        # Numbered points
        elif re.match(r"^\d+\.\s", line):
            story.append(
                Paragraph(
                    markdown_to_reportlab(line),
                    body_style
                )
            )

        else:
            story.append(
                Paragraph(
                    markdown_to_reportlab(line),
                    body_style
                )
            )

    # Header and footer on every page
    def add_page_design(canvas, doc):

        canvas.saveState()

        page_width, page_height = A4

        # Top pink line
        canvas.setStrokeColor(PINK)
        canvas.setLineWidth(2)
        canvas.line(
            20 * mm,
            page_height - 12 * mm,
            page_width - 20 * mm,
            page_height - 12 * mm
        )

        # Footer line
        canvas.setStrokeColor(LIGHT_PINK)
        canvas.setLineWidth(0.8)
        canvas.line(
            20 * mm,
            15 * mm,
            page_width - 20 * mm,
            15 * mm
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)

        canvas.drawString(
            20 * mm,
            10 * mm,
            "Generated by QuestionAI"
        )

        canvas.drawRightString(
            page_width - 20 * mm,
            10 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_design,
        onLaterPages=add_page_design
    )

    buffer.seek(0)

    return buffer
