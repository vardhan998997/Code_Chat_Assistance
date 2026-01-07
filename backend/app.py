from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

VECTOR_PATH = "vectorstore/index"

class Question(BaseModel):
    query: str

app = FastAPI()

embeddings = HuggingFaceEmbeddings()
db = FAISS.load_local(VECTOR_PATH, embeddings, allow_dangerous_deserialization=True)

@app.post("/ask")
def ask_codebase(q: Question):

    docs = db.similarity_search(q.query, k=4)

    context = ""
    for d in docs:
        context += f"\nFrom file: {d.metadata['source']}\n\n{d.page_content}\n\n"

    answer = f"""
Question: {q.query}

Relevant Code Snippets:
{context}

Explanation:
This code is likely related to your query based on semantic similarity embeddings.
"""

    return {"answer": answer}
