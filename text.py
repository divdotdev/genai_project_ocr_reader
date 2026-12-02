from pypdf import PdfReader
from PIL import Image

reader = PdfReader("/Users/divyanshsmacbook/Desktop/python_2/sample pdf/digital.pdf")

print(len(reader.pages))

for page in reader.pages:
    text = page.extract_text()
    print(text)