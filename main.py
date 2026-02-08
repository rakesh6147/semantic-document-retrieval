# ----------- Imports -----------
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

import os


# ----------- Configuration -----------
PDF_PATH = "Data/example.pdf"     # Path to PDF file
CHUNK_SIZE = 500                  # Size of each text chunk
CHUNK_OVERLAP = 100               # Overlap between chunks
TOP_K = 3                         # Number of results to retrieve
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# ----------- Step 1: Load Document -----------
def load_documents(pdf_path):
    """
    Load PDF and return LangChain Document objects.
    Each document contains text and metadata (including page number).
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found at path: {pdf_path}")

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    return documents


# ----------- Step 2: Text Chunking -----------
def chunk_documents(documents, chunk_size, chunk_overlap):
    """
    Split documents into smaller chunks.
    Metadata (like page number) is preserved.
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = text_splitter.split_documents(documents)

    # Add chunk index manually
    for idx, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = idx

    return chunks


# ----------- Step 3: Load Embedding Model -----------
def load_embedding_model(model_name):
    """
    Load HuggingFace embedding model.
    """
    embedding_model = HuggingFaceEmbeddings(model_name=model_name)
    return embedding_model


# ----------- Step 4: Create Vector Store -----------
def create_vector_store(chunks, embedding_model):
    """
    Create FAISS vector store from document chunks.
    """
    vector_store = FAISS.from_documents(chunks, embedding_model)
    return vector_store


# ----------- Step 5: Retrieve Top-K Results -----------
def retrieve_top_k(vector_store, query, k):
    """
    Perform similarity search and return top-k relevant chunks.
    """
    results = vector_store.similarity_search_with_score(query, k=k)

    formatted_results = []

    for doc, score in results:
        formatted_results.append({
            "chunk_text": doc.page_content,
            "score": float(score),
            "source": doc.metadata.get("source", "unknown"),
            "page": doc.metadata.get("page", "N/A"),
            "chunk_id": doc.metadata.get("chunk_id", "N/A")
        })

    return formatted_results


# ----------- Main Execution -----------
def main():
    print("\n==============================")
    print("Semantic Document Retrieval System")
    print("==============================\n")

    print("Loading document...")
    documents = load_documents(PDF_PATH)

    print("Chunking document...")
    chunks = chunk_documents(documents, CHUNK_SIZE, CHUNK_OVERLAP)

    print("Loading embedding model...")
    embedding_model = load_embedding_model(EMBEDDING_MODEL)

    print("Creating vector store...")
    vector_store = create_vector_store(chunks, embedding_model)

    print("\nSystem Ready! Enter your query.\n")

    while True:
        query = input("Query (type 'exit' to quit): ")

        if query.lower() == "exit":
            print("Exiting system. Goodbye!")
            break

        results = retrieve_top_k(vector_store, query, TOP_K)

        print("\n==============================")
        print(f"Top {TOP_K} Relevant Chunks")
        print("==============================\n")

        for idx, result in enumerate(results, 1):
            print(f"Result {idx}")
            print("-" * 40)
            print("\nChunk Text:\n")
            print(result['chunk_text'])
            print(f"Score    : {round(result['score'], 4)}")
            print(f"Source : {result['source']}")
            print(f"Page     : {result['page']}")
            print(f"Chunk ID : {result['chunk_id']}")
            print("\n" + "=" * 80 + "\n")


# ----------- Run Program -----------
if __name__ == "__main__":
    main()
