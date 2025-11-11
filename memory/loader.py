from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from memory.store import vector_store


def load_all_pdfs(base_path: str):
    """Load all PDFs from the given folder and add them to the vector store."""
    pdf_dir = Path(base_path) / "experiences"
    pdf_files = list(pdf_dir.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDFs found in {pdf_dir}")
        return

    all_docs = []
    for file_path in pdf_files:
        print(f"Loading {file_path.name}...")
        loader = PyPDFLoader(str(file_path))
        docs = loader.load()
        all_docs.extend(docs)

    # Split into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )
    all_splits = text_splitter.split_documents(all_docs)
    print(f"Split {len(pdf_files)} PDFs into {len(all_splits)} chunks.")

    # Add to vector store
    vector_store.add_documents(all_splits)
    print("Vector store updated and persisted successfully.")


if __name__ == "__main__":
    default_path = Path.home() / "Documents" / "personal" / "ghost-writer"
    user_input = input(
        f"Enter the base folder path (default: {default_path}): "
    ).strip()

    base_path = Path(user_input) if user_input else default_path

    # Validate that path exists
    if not base_path.exists():
        print(f"Path not found: {base_path}")
    else:
        print(f"Using base path: {base_path}")
        load_all_pdfs(base_path)
