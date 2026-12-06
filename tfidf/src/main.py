from tfidf.src.ingestion.loaders import load_documents


def main() -> None:
    documents = load_documents()
    print(f"Loaded {len(documents)} documents")


if __name__ == "__main__":
    main()
