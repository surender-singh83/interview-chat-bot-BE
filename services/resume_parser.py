import pdfplumber

def parse_resume(file_bytes):
    with open("temp.pdf", "wb") as f:
        f.write(file_bytes)

    text = ""
    with pdfplumber.open("temp.pdf") as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    
    return text

