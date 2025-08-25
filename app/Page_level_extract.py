from rank_bm25 import BM25Okapi

def extract_best_paragraph(query, doc_text):
    paragraphs = [p for p in doc_text.split("\n\n") if p.strip()]
    tokenized_paras = [p.split(" ") for p in paragraphs]
    bm25 = BM25Okapi(tokenized_paras)
    query_tokens = query.split(" ")
    scores = bm25.get_scores(query_tokens)
    top_idx = scores.argsort()[::-1][0]
    return paragraphs[top_idx]
