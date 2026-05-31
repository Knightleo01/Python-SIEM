from reportlab.pdfgen import canvas

def generate_report(alerts):

    pdf = canvas.Canvas(
        "report.pdf"
    )

    y = 800

    for alert in alerts:

        pdf.drawString(
            100,
            y,
            str(alert)
        )

        y -= 20

    pdf.save()