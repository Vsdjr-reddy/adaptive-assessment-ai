import pdfplumber

def extract_questions_from_pdf(path):
    questions = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                lines = text.split("\n")
                questions.extend([l for l in lines if "?" in l])
    return questions