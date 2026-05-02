import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import pandas as pd
model = SentenceTransformer('BAAI/bge-m3')

documents=[]
index=None


def read_csv(file_path: str) -> str:
    df = pd.read_csv(file_path)
    return df.to_string(index=False)

def read_pdf(file_path):
    reader=PdfReader(file_path)
    text=''
    for page in reader.pages:
        page_text=page.extract_text()
        if page_text:
            text+=page_text+'\n'
    return text

def read_txt(file_path):
    with open(file_path,'r',encoding='utf-8') as f:
        return f.read()

def chunk_txt(text,chunk_size=500,overlap=50):
    chunks=[]
    start=0
    while start<len(text):
        end=start+chunk_size
        chunk=text[start:end].strip()
        if len(chunk) > 50:
            chunks.append(chunk)
        start+=chunk_size-overlap
    return chunks
def upload_document(file_path):
    global index,documents
    if file_path.endswith('.pdf'):
        text=read_pdf(file_path)
    elif file_path.endswith('.txt'):
        text=read_txt(file_path)
    elif file_path.endswith(".csv"):
        text = read_csv(file_path)
    else:
        raise ValueError('Unsupported file type(Must be .pdf, .txt or .csv)')
    chunks=chunk_txt(text)
    documents.extend(chunks)

    embedding=model.encode(chunks)
    embedding=np.array(embedding).astype('float32')

    index=faiss.IndexFlatL2(embedding.shape[1])
    index.add(embedding)
    print(f"Indexed {len(chunks)} chunks from document: {file_path}")
    return 'Document uploaded and indexed successfully.'
def search_chunk(query,k=3):

    if index is None:
        return 'No documents indexed yet.'
    query_embedding=model.encode([query])
    query_embedding=np.array(query_embedding).astype('float32')
    distances,indices=index.search(query_embedding,k)
    results=[documents[i] for i in indices[0] if i<len(documents)]
    return results