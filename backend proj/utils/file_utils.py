import docx
import PyPDF2

def extract_text_from_file(file):
    if file.filename.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file.file)
        text = "".join(page.extract_text() for page in reader.pages)
        return text

    elif file.filename.endswith(".docx"):
        doc = docx.Document(file.file)
        return "\n".join(p.text for p in doc.paragraphs)

    else:
        return file.file.read().decode("utf-8")
