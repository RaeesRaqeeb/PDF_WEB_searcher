# database.py
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "pdf_corpus.db")

def get_connection():
    """Return a new database connection."""
    return sqlite3.connect(DB_PATH)

def init_db():
    """Create the documents and pages tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT UNIQUE,
        title TEXT,
        Number_pages INTEGER,
        added_date TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        doc_id INTEGER NOT NULL,
        file_name TEXT,
        page_num INTEGER,
        content TEXT,
        FOREIGN KEY(doc_id) REFERENCES documents(id)
    )
    """)

    conn.commit()
    conn.close()

def clear_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS documents")
    cursor.execute("DROP TABLE IF EXISTS pages")
    conn.commit()
    conn.close()

def insert_document(path, title, num_pages):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO documents(path, title, Number_pages) VALUES (?, ?, ?)",
        (path, title, num_pages)
    )
    cursor.execute("SELECT id FROM documents WHERE path = ?", (path,))
    doc_id = cursor.fetchone()[0]
    conn.commit()
    conn.close()
    return doc_id

def insert_page(file_name, doc_id, page_num, content):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO pages(file_name, doc_id, page_num, content) VALUES (?, ?, ?, ?)",
        (file_name, doc_id, page_num, content)
    )
    conn.commit()
    conn.close()
