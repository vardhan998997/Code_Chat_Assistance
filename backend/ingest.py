import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from git import Repo

REPO_PATH = "repo"
VECTOR_PATH = "vectorstore/index"

def clone_repo(repo_url):
    if os.path.exists(REPO_PATH):
        print("Repo already exists, pulling changes...")
        repo = Repo(REPO_PATH)
        repo.remotes.origin.pull()
    else:
        print("Cloning repository...")
        Repo.clone_from(repo_url, REPO_PATH)

def load_source_files():
    documents = []
    for root, _, files in os.walk(REPO_PATH):
        for file in files:
            if file.endswith((".py", ".js", ".ts", ".java", ".md")):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
                    documents.append((path, text))
    return documents

def build_vector_index(repo_url):
    clone_repo(repo_url)
    docs = load_source_files()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    texts = []
    metadatas = []

    for path, content in docs:
        chunks = text_splitter.split_text(content)
        for chunk in chunks:
            texts.append(chunk)
            metadatas.append({"source": path})

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_texts(texts, embeddings, metadatas=metadatas)

    os.makedirs("vectorstore", exist_ok=True)
    db.save_local(VECTOR_PATH)

    print("Index saved successfully!")

if __name__ == "__main__":
    url = input("Enter GitHub repo URL: ")
    build_vector_index(url)
