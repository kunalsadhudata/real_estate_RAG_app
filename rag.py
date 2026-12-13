import chromadb

from uuid import uuid4
from pathlib import Path
import os

from dotenv import load_dotenv
from huggingface_hub import login

#Document Loaders
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
)

#Text Splitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Vector database
from langchain_chroma import Chroma

#LLM
from langchain_groq import ChatGroq

#Embeddings
from langchain_huggingface import HuggingFaceEmbeddings

#Modern Retreival chain
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)
from langchain_core.prompts import ChatPromptTemplate

#Load Environment Variables
load_dotenv()

#Configuration
CHUNK_SIZE = 1000
EMBEDDING_MODEL = "Alibaba-NLP/gte-base-en-v1.5"

VECTOR_STORE_DIR = Path(__file__).parent / "resource/vector_store"

COLLECTION_NAME = "real_estate"

hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

#Hugging Face authentication (optional for public models)
if hf_token:
    login(token=hf_token)

#Global Components
llm = None
vector_store = None

#Intialize LLM and Vector Database

# Initialize LLM and Vector Database
def initialize_compnents():

    global llm, vector_store

    if llm is None:
        llm = ChatGroq(
            model="qwen/qwen3.8-27b",
            temperature=0.9,
            max_tokens=500
        )

    if vector_store is None:

        ef = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={"trust_remote_code": True}
        )

        VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)

        # Explicit local persistent ChromaDB client
        client = chromadb.PersistentClient(
            path=str(VECTOR_STORE_DIR)
        )

        vector_store = Chroma(
            client=client,
            collection_name=COLLECTION_NAME,
            embedding_function=ef
        )


def process_documents(file_paths):
    """
    Loads PDF, DOCX AND TXT files,
    splits them into chunks and stores them in ChromaDB.
    """

    yield "Intialiaze components....✅"

    initialize_compnents()

    #Reset existing collection()
    vector_store.reset_collection()

    yield "Resetting vector store ...✅"

    #Load Documents
    data=[]

    for file_path in file_paths:

        file_path = Path(file_path)
        ext=file_path.suffix.lower()

        if ext == ".pdf":
            loader = PyPDFLoader(str(file_path))

        elif ext == ".docx":
            loader = Docx2txtLoader(str(file_path))

        elif ext == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )

        else:
            yield f"⚠️ Skipping unsuported file type: {file_path.name}"
            continue

        data.extend(loader.load())

    if not data:
        yield "No supported documents found.❌"
        return

    yield "Splitting text into chunks...✅"

    #Split Documents
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", " "],
        chunk_size=CHUNK_SIZE,
        chunk_overlap=150
    )

    docs = text_splitter.split_documents(data)

    if not docs:
        yield "No text chunks generated.❌"
        return
    
    yield "Adding chunks to vector database...✅"

    #Generate unique ID's
    uuids=[str(uuid4()) for _ in range(len(docs))]

    #Store documents in ChromaDB
    vector_store.add_documents(
    docs,
    ids=uuids
)

    yield "Done adding docs to vector database...✅"

#Generate answers using RAG
def generate_answer(query):
    """
    Retrieves relevant document chunks and
    generates an answer using the Groq LLM.
    """

    global llm, vector_store

    if vector_store is None or llm is None:
        initialize_compnents()

    #Define propmt
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a helpful real estate assistants.

            Answer the question using only the
            information provided in the context.

            If the answer is not available in the
            context, clearly state that you don't know.

            Do not make up information.

            Context:
            {context}
            """
        ),
        ("human","{input}")
    ])

    #Create document combination chain
    document_chain = create_stuff_documents_chain(
        llm,
        prompt
    )

    #Create Retreival Chain
    retreival_chain = create_retrieval_chain(
        vector_store.as_retriever(
            search_kwargs={"k":4}
        ),
        document_chain
    )

    #Execute RAG Pipeline
    result = retreival_chain.invoke({
        "input": query
    })

    #Extract Answer
    answer = result["answer"]

    #Extract source documents
    sources = list(set(
        doc.metadata.get("source", "Unknown")
        for doc in result.get("context", [])
    ))

    return answer, sources