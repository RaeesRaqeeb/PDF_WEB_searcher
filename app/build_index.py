# build_index.py
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from app.database import get_connection

def build_index_func():
    conn = get_connection() 
    cursor = conn.cursor()
    cursor.execute("SELECT id, content FROM pages")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No documents found in DB. Run ingest.py first.")
        return

    doc_ids, docs = zip(*rows)
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(docs)

    joblib.dump((vectorizer, tfidf_matrix, doc_ids, docs), "Content_tfidf_index.pkl")
    print("TF-IDF index built & saved.")

def Doc_retrival():
    conn=get_connection()
    cursor = conn.cursor()
    cursor.execute("select id, title from documents")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("No such documents exist")
        return
    id,title= zip(*rows)
    vectorizer = TfidfVectorizer(stop_words="english")
    Tfidf_matrix = vectorizer.fit_transform(title)
    joblib.dump((vectorizer, Tfidf_matrix, id, title), "Doc_tfidf_index.pkl")

    print("Doc index created TF-IDF index ")
    
    

build_index_func()
Doc_retrival()