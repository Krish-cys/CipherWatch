from reportlab.pdfgen import canvas


def generate_pdf(filename, report):

    pdf = canvas.Canvas(filename)

    pdf.drawString(
        50,
        800,
        "CipherWatch Quantum Readiness Report"
    )

    y = 760

    for key, value in report.items():

        pdf.drawString(
            50,
            y,
            f"{key}: {value}"
        )

        y -= 25

    pdf.save()
