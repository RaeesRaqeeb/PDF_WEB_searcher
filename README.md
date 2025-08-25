<h1>This is PDF searching web based tool made using TF-IDF, Okapi BM 25 and FASTAPI in Python. </h1>
---

## 📄 Project: PDF Searcher Tool

### 🔹 Description

The **PDF Searcher Tool** is a lightweight search engine built with **FastAPI**, **TF-IDF**, and **Cosine Similarity** that perform semantic keyword searches across them. Instead of manually opening each file, the tool scans and retrieves the most relevant document sections that match the user’s query.

### 🔹 Features

* 🔍 Search using **TF-IDF + Cosine Similarity**
* ⚡ Fast and scalable backend with **FastAPI**
* 📑 Returns the most relevant document passages, not just file names
* 🖥️ Simple and extendable structure — easy to integrate with a frontend

### 🔹 Tech Stack

* **Python**
* **FastAPI** (backend framework)
* **PyMuPDF (fitz)** for PDF parsing
* **Scikit-learn** for TF-IDF + similarity calculations
* **SQLite** for storage (can be replaced with other DBs)

### 🔹 Future Improvements

* Add a **sentence-transformer re-ranker** for more accurate results
* Build a simple **React/HTML frontend** for non-technical users
* Enhance indexing with **FAISS** or **Embeddings** for semantic search

---

⚡ **Use Case**: Perfect for students, researchers, or teams who need to quickly search through large collections of PDF documents.

---

Requirements.txt contain all the required libraries and packages to run this. 

first run the Adding_to_DB.py 

Then Run Build_index.py

and at the end run the server.py file. 

<h3>commands:</h3>
python -m app.Adding_to_DB 

python -m app.build_index

uvicorn app.server:app --reload

<img width="858" height="725" alt="image" src="https://github.com/user-attachments/assets/0dc32e00-54ad-450e-baf7-92fe8b9392ea" />
