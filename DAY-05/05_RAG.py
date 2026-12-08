
from src.loader import load_folder

def main():
    print("Starting document ingestion...")

    documents = load_folder("data")

    print("\nIngestion completed.")
    print(f"Total document objects: {len(documents)}")

    for index, document in enumerate(documents, start=1):
        print(f"\n--- Document {index} ---")
        print("Source:", document["metadata"]["source"])
        print("Metadata:", document["metadata"])
        print("Content:", document["page_content"][:300])

if __name__ == "__main__":
    main()