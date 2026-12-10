
from pathlib import Path

from src.cleaner import clean_text
from src.metadata import create_metadata

def main():
    file_path = Path("data/sample.txt")

    raw_text = file_path.read_text(encoding="utf-8")

    print("----- RAW TEXT -----")
    print(raw_text)

    cleaned_text = clean_text(raw_text)

    print("\n----- CLEANED TEXT -----")
    print(cleaned_text)

    metadata = create_metadata(
        str(file_path),
        cleaned_text
    )

    document = {
        "page_content": cleaned_text,
        "metadata": metadata
    }

    print("\n----- DOCUMENT OBJECT -----")
    print(document)

if __name__ == "__main__":
    main()