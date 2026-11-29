# exporters.py
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from docx import Document
from db import load_messages

def export_pdf(conv_id, filename="conversation.pdf"):
    msgs = load_messages(conv_id)
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    y = height - 40

    for role, text, ts in msgs:
        c.drawString(40, y, f"{ts} — {role.upper()}:")
        y -= 20
        for line in text.split("\n"):
            c.drawString(40, y, line[:100])
            y -= 15
            if y < 40:
                c.showPage()
                y = height - 40
        y -= 10
    c.save()
    return filename


def export_doc(conv_id, filename="conversation.docx"):
    msgs = load_messages(conv_id)

    doc = Document()
    for role, text, ts in msgs:
        doc.add_paragraph(f"{ts} — {role.upper()}:")
        for line in text.split("\n"):
            doc.add_paragraph(line)
        doc.add_paragraph("")
    doc.save(filename)
    return filename
