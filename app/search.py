import joblib
from app.database import get_connection
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = None
tfidf_matrix = None
doc_ids = None
docs = None

def load_index():
    global vectorizer, tfidf_matrix, doc_ids, docs
    try:
        vectorizer, tfidf_matrix, doc_ids, docs = joblib.load("Content_tfidf_index.pkl")
    except:
        print("No index found. Run build_index.py first.")

def search_documents_by_name(query, top_k=5):
    vectorizer, tfidf_matrix, ids, titles = joblib.load("Doc_tfidf_index.pkl")
    query_vec = vectorizer.transform([query])
    scores = (query_vec @ tfidf_matrix.T).toarray().flatten()

    ranked = sorted(
        zip(ids, titles, scores),
        key=lambda x: x[2],
        reverse=True
    )[:top_k]

    return ranked

def get_pages_by_doc(doc_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT content FROM pages WHERE doc_id=?", (doc_id,))
    rows = cursor.fetchall()
    conn.close()
    return [r[0] for r in rows]


def search_inside_doc(query, doc_id, top_k=5):
    pages = get_pages_by_doc(doc_id)
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(pages)

    query_vec = vectorizer.transform([query])
    scores = (query_vec @ tfidf_matrix.T).toarray().flatten()

    ranked = sorted(
        zip(pages, scores),
        key=lambda x: x[1],
        reverse=True
    )[:top_k]

    return ranked



def bm25_inside_doc(query, doc_id, top_k=3):
    pages = get_pages_by_doc(doc_id)
    tokenized_pages = [p.split() for p in pages]
    bm25 = BM25Okapi(tokenized_pages)
    scores = bm25.get_scores(query.split())
    ranked_idx = scores.argsort()[::-1][:top_k]
    return [pages[i] for i in ranked_idx]
