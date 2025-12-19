import pdfplumber


def load_pdf(file):
    return pdfplumber.open(file)
