from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

from shared.config import DOCUMENTS_DIR


def load_documents() -> list[Document]:
    if not DOCUMENTS_DIR.is_dir():
        raise FileNotFoundError(f"Documents directory not found: {DOCUMENTS_DIR}")

    documents: list[Document] = []
    supported_suffixes = {".md", ".txt", ".pdf"}

    for file_path in sorted(DOCUMENTS_DIR.rglob("*")):
        if not file_path.is_file() or file_path.suffix.lower() not in supported_suffixes:
            continue

        source = str(file_path.relative_to(DOCUMENTS_DIR))

        if file_path.suffix.lower() == ".pdf":
            loaded_documents = PyPDFLoader(str(file_path)).load()
            for document in loaded_documents:
                document.metadata["source"] = source
            documents.extend(loaded_documents)
        else:
            documents.append(
                Document(
                    page_content=file_path.read_text(encoding="utf-8"),
                    metadata={"source": source},
                )
            )

    return documents
