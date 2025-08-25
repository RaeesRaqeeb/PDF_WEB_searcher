import os
import fitz  
from app.database import init_db, clear_db, insert_document, insert_page

pdf_dir = os.path.join(os.path.dirname(__file__), "Data")

def ingest_pdf(pdf_dir):
    clear_db()
    init_db()

    if os.path.isdir(pdf_dir):
        pdf_files = [os.path.join(pdf_dir, f) for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]
    else:
        pdf_files = [pdf_dir]

    for path in pdf_files:
        file_name = os.path.basename(path)
        doc = fitz.open(path)
        total_pages = len(doc)

        doc_id = insert_document(path, file_name, total_pages)

        for page_num, page in enumerate(doc):
            text = page.get_text()
            if text.strip():
                insert_page(file_name, doc_id, page_num, text)
                print(f"Inserted page {page_num} of {file_name}")

    print("All PDFs have been stored in sqlite database!")

if __name__ == "__main__":
    ingest_pdf(pdf_dir)
