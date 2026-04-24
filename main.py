from fastapi import FastAPI, UploadFile, File
from typing import List
import shutil
import os
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama

app = FastAPI()

UPLOAD_DIR = "docs2"
VECTOR_DB = "vectorstore"

os.makedirs(UPLOAD_DIR, exist_ok=True)

# Load embedding + LLM
embedding = HuggingFaceEmbeddings()
llm = Ollama(model="mistral:latest")

vectorstore = None
qa_chain = None

@app.post("/upload/")
async def upload_files(files: List[UploadFile] = File(...)):
    global vectorstore, qa_chain

    docs2 = []

    for file in files:
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        loader = PyPDFLoader(file_path)
        docs2.extend(loader.load())

    # Split
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(docs2)

    # Create vector DB
    vectorstore = FAISS.from_documents(chunks, embedding)
    vectorstore.save_local(VECTOR_DB)

    # Create QA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )

    return {"message": "Files uploaded and processed"}

@app.post("/query/")
async def query(q: str):
    global qa_chain

    if qa_chain is None:
        return {"error": "Upload documents first"}

    result = qa_chain.run(q)
    return {"response": result}
