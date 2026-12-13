# 📄 Smart Document Answer Bot using RAG

An AI-powered Smart Document Answer Bot that allows users to upload PDF, DOCX, and TXT documents and ask questions using natural language. The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate context-aware answers using a Large Language Model (LLM).

## 🚀 Project Overview

The Smart Document Answer Bot simplifies document analysis by allowing users to interact with their documents through a conversational interface.

Instead of manually searching through lengthy documents, users can upload files, process their content, and ask questions. The system retrieves relevant document chunks from a vector database and uses an LLM to generate accurate answers based on the retrieved context.

## ✨ Key Features

- **Multiple Document Upload:** Supports PDF, DOCX, and TXT files.
- **Document Processing:** Extracts and processes text from uploaded documents.
- **Text Chunking:** Splits large documents into smaller chunks for efficient retrieval.
- **Text Embeddings:** Converts document chunks into numerical vector representations.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Semantic Search:** Retrieves relevant document information based on user queries.
- **AI-Powered Answers:** Generates context-aware responses using Groq LLM.
- **Source Retrieval:** Displays source document information associated with retrieved answers.
- **Interactive Interface:** Provides a simple interface built using Streamlit.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangChain | RAG pipeline and LLM integration |
| Groq | LLM inference |
| Hugging Face | Text embedding models |
| Alibaba-NLP GTE | Text embedding model |
| ChromaDB | Vector database |
| PyPDF | PDF document loading |
| Docx2txt | DOCX document loading |
| RecursiveCharacterTextSplitter | Text chunking |

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Processing Pipeline

1. User uploads PDF, DOCX, or TXT documents.
2. Document loaders extract the text.
3. Recursive Character Text Splitter divides the extracted text into chunks.
4. Hugging Face Embedding Model converts text chunks into embeddings.
5. ChromaDB stores the embeddings and associated document metadata.

### Question Answering Pipeline

1. User enters a natural-language question.
2. The question is processed by the retrieval pipeline.
3. ChromaDB searches for the most relevant document chunks.
4. The retrieved context is passed to the Groq LLM.
5. The LLM generates an answer using the retrieved information.
6. The application displays the answer and available source information.

## 🔄 RAG Workflow

```text
        DOCUMENT UPLOAD
               |
               v
       DOCUMENT LOADERS
               |
               v
        TEXT EXTRACTION
               |
               v
          TEXT CHUNKING
               |
               v
       HUGGING FACE EMBEDDINGS
               |
               v
           CHROMADB
        (Vector Storage)
               |
               |
        USER QUESTION
               |
               v
        SEMANTIC RETRIEVAL
               |
               v
       RELEVANT DOCUMENTS
               |
               v
           GROQ LLM
               |
               v
        GENERATED ANSWER
               |
               v
         STREAMLIT UI
```

## 📂 Project Structure

```text
real_estate_RAG_app/
│
├── main.py                 # Streamlit application
├── rag.py                  # RAG pipeline and backend logic
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── .gitignore              # Git ignored files
├── .env                    # API credentials (not uploaded)
│
└── resource/
    └── vector_store/       # Persistent ChromaDB storage
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kunalsadhudata/real_estate_RAG_app.git
```

### 2. Navigate to the Project Directory

```bash
cd real_estate_RAG_app
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
```

The Hugging Face token is optional for public models, but can be used for authentication.

**Important:** Never upload your `.env` file or expose API keys on GitHub.

### 6. Run the Application

```bash
streamlit run main.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🧠 Core Configuration

The RAG pipeline uses the following configuration:

| Parameter | Value |
|---|---|
| Chunk Size | 1000 characters |
| Chunk Overlap | 150 characters |
| Embedding Model | Alibaba-NLP/gte-base-en-v1.5 |
| Vector Database | ChromaDB |
| Collection Name | real_estate |
| Retrieval Count (Top-K) | 4 |
| LLM Provider | Groq |

## 📊 Example Use Case

**Example Document:** Real Estate Market Report

Users can upload a real estate report and ask questions such as:

- What is the average monthly rent for a two-bedroom apartment in Austin?
- Which neighbourhood experienced the highest year-over-year price appreciation?
- Why did the industrial real estate sector perform strongly in 2024?
- Compare the residential and commercial real estate markets.
- What investment opportunities are recommended in the report?

The application retrieves relevant information from the uploaded document and generates answers using the RAG pipeline.

## 🔐 Limitations

- Answers depend on the information available in uploaded documents.
- The quality of responses depends on document extraction and retrieval accuracy.
- Internet access is required for external model services.
- Groq API availability and model access are subject to account limits.
- Complex tables and scanned documents may require additional OCR processing.
- Processing a new document set resets the existing ChromaDB collection in the current implementation.

## 🚀 Future Enhancements

- Support for additional document formats.
- OCR integration for scanned PDF documents.
- Conversation history and multi-turn question answering.
- Improved source citations with page numbers.
- Advanced document filtering and metadata-based retrieval.
- Support for multiple independent document collections.
- Enhanced deployment and cloud-based vector storage.

## 👨‍💻 Author

**Kunal Sadhu**

BSc Information Technology

GitHub: [@kunalsadhudata](https://github.com/kunalsadhudata)

## 📜 License

No open-source license has been assigned to this repository yet.

---

⭐ If you find this project interesting, consider starring the repository!