from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

if __name__ == "__main__":
    text = load_pdf("/Users/divyanshsmacbook/Desktop/Gen_AI_3D/sample/epa_sample_letter_sent_to_commissioners_dated_february_29_2015.pdf")
    print(text[:300])  # Print the first 300 characters of the extracted text\