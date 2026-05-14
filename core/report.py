from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_report(filename, score, genre, bpm, rms, brightness, flatness):
    file_path = f"{filename}_report.pdf"
    c = canvas.Canvas(file_path, pagesize=letter)

    c.drawString(50, 750, "HitMaker AI - Audio Analysis Report")
    c.drawString(50, 720, f"Genre: {genre}")
    c.drawString(50, 700, f"Score: {score}")
    c.drawString(50, 680, f"BPM: {bpm}")
    c.drawString(50, 660, f"RMS: {rms}")
    c.drawString(50, 640, f"Brightness: {brightness}")
    c.drawString(50, 620, f"Flatness: {flatness}")

    c.save()
    return file_path