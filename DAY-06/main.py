
from src.parser import parse_folder


def main():
    print("Starting document parsing...")

    documents = parse_folder("data")

    print("\nParsing completed.")
    print("Total document objects:", len(documents))

    for number, document in enumerate(
        documents,
        start=1
    ):
        print(f"\nDocument {number}")
        print("Metadata:", document["metadata"])
        print("Content:", document["page_content"][:300])


if __name__ == "__main__":
    main()
