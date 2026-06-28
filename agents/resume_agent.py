from parser.pdf_parser import extract_text_from_pdf
from parser.text_cleaner import clean_extracted_text
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from chains.resume_chain import get_resume_chain
from schemas.resume_schema import ResumeSchema
import os

class ResumeAgent:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.chain = get_resume_chain()

    def process(self, pdf_path: str):
        raw_text = extract_text_from_pdf(pdf_path)
        clean_text = clean_extracted_text(raw_text)
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
        chunks = text_splitter.split_text(clean_text)
        
        vector_store = FAISS.from_texts(chunks, self.embeddings)
        
        # Query vector store for profile data synthesis
        retriever = vector_store.as_retriever(search_kwargs={"k": 4})
        relevant_docs = retriever.invoke("Extract technical skills, job experience, qualifications, and project details.")
        context = "\n".join([doc.page_content for doc in relevant_docs])
        
        structured_data = self.chain.invoke({"context": context})
        return structured_data, vector_store