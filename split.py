from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf
def split_text(text):
    splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200,separators=["\n\n", "\n", ".", " "])
    chunks = splitter.create_documents([text])
    return chunks

if __name__ == "__main__":
    chunks=split_text(text=load_pdf("sample/epa_sample_letter_sent_to_commissioners_dated_february_29_2015.pdf"))
    print(len(chunks))
    print(chunks[0].page_content)
    