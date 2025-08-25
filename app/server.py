from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.search import search_documents_by_name,search_inside_doc
from app.Page_level_extract import extract_best_paragraph
from app.Adding_to_DB import ingest_pdf
from app.build_index import build_index_func

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def index():
    return open("templates/search.html", encoding="utf-8").read()

@app.get("/search_docs_by_name")
def search_docs_by_name_endpoint(query: str, top_k: int = 5):
    raw_results = search_documents_by_name(query, top_k=top_k)
    results = []
    for r in raw_results:
        doc_id, title, score = r
        results.append({
            "id": int(doc_id),
            "title": title,
            "score": float(score)
        })
    return {"results": results}

@app.get("/search_inside_doc")
def search_inside_doc_endpoint(doc_id: int, query: str, top_k: int = 5):
    raw_results = search_inside_doc(query, doc_id, top_k=top_k)
    results = []
    for r in raw_results:
        content, score = r
        results.append({
            "content": content,
            "score": float(score)
        })
    return {"results": results}

@app.get("/Page_level_extract")
def answer(query: str):
    """Find best span using BM25 on top doc paragraphs"""
    top_doc = search_docs(query, top_k=1)[0]
    best_para = extract_best_paragraph(query, top_doc[1])
    return {
        "query": query,
        "doc_id": top_doc[0],
        "best_paragraph": best_para
    }
