from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from pathlib import Path

output = Path.home() / "Week4_Mediroza/M2_PDFs/Synthetic"
output.mkdir(parents=True, exist_ok=True)

samples = [
    ("Training_Report_01.pdf", "SYNTHETIC TRAINING REPORT 01",
     "Sample laboratory report. All names and results are fictional."),
    ("Training_Report_02.pdf", "SYNTHETIC TRAINING REPORT 02",
     "Sample laboratory report. All names and results are fictional."),
    ("Training_Report_03.pdf", "SYNTHETIC TRAINING REPORT 03",
     "Sample laboratory report. All names and results are fictional.")
]

for filename, heading, description in samples:
    path = output / filename
    pdf = canvas.Canvas(str(path), pagesize=A4)
    pdf.setTitle(heading)
    pdf.drawString(72, 780, heading)
    pdf.drawString(72, 745, description)
    pdf.drawString(72, 710, "Created solely for cybersecurity training.")
    pdf.save()
    print(f"Created: {path}")
