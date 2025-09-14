import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def ingest_pdf(pdf_path):
    """Load, split, and store a PDF in ChromaDB."""
    try:
        # Load PDF
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()
        
        # Split text into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            add_start_index=True
        )
        chunks = text_splitter.split_documents(documents)
        
        # Create embeddings and store in vector database
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )
        
        # Create Chroma instance - persistence is now automatic
        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory="./chroma_db"
        )
        
        # No need to call .persist() - it's automatic in newer versions
        return f"Successfully processed {len(chunks)} chunks from PDF."
    
    except Exception as e:
        return f"Error processing PDF: {str(e)}"

def query_base_paper(question):
    """Query the ingested base paper for relevant information."""
    try:
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        vector_store = Chroma(
            persist_directory="./chroma_db", 
            embedding_function=embeddings
        )
        
        # Search for relevant chunks
        results = vector_store.similarity_search(question, k=3)
        context = "\n\n".join([doc.page_content for doc in results])
        return context
    
    except Exception as e:
        return f"Error querying base paper: {str(e)}"