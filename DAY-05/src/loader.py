
from pathlib import Path
import csv

from pypdf import PdfReader
from docx import Document as DocxDocument
from bs4 import BeautifulSoup

def make_document(text, source, **extra_metadata):
    """Create a consistent document structure."""
    return {
        "page_content": text.strip(),
        "metadata": {
            "source": str(source),
            **extra_metadata
        }
    }

def load_txt(file_path):
    path = Path(file_path)
    text = path.read_text(encoding="utf-8")

    return [
        make_document(text, path)
    ]

def load_pdf(file_path):
    path = Path(file_path)
    reader = PdfReader(str(path))

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                make_document(
                    text,
                    path,
                    page=page_number
                )
            )

    return documents

def load_docx(file_path):
    path = Path(file_path)
    word_doc = DocxDocument(str(path))

    paragraphs = [
        paragraph.text
        for paragraph in word_doc.paragraphs
        if paragraph.text.strip()
    ]

    # Basic paragraph extraction.
    # Table extraction will be improved in a later exercise.
    text = "\n".join(paragraphs)

    return [
        make_document(text, path)
    ] if text else []

def load_html(file_path):
    path = Path(file_path)
    html = path.read_text(encoding="utf-8")

    soup = BeautifulSoup(html, "html.parser")

    # Remove common non-content elements.
    for element in soup(["script", "style", "noscript"]):
        element.decompose()

    text = soup.get_text(separator=" ", strip=True)

    return [
        make_document(text, path)
    ] if text else []

def load_csv(file_path):
    path = Path(file_path)
    documents = []

    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            text = "\n".join(
                f"{key}: {value}"
                for key, value in row.items()
                if key is not None and value is not None
            )

            documents.append(
                make_document(
                    text,
                    path,
                    row=row_number
                )
            )

    return documents

def load_document(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    extension = path.suffix.lower()

    loaders = {
        ".txt": load_txt,
        ".pdf": load_pdf,
        ".docx": load_docx,
        ".html": load_html,
        ".htm": load_html,
        ".csv": load_csv,
    }

    loader = loaders.get(extension)

    if loader is None:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    return loader(path)

def load_folder(folder_path):
    folder = Path(folder_path)

    if not folder.is_dir():
        raise NotADirectoryError(
            f"Folder not found: {folder}"
        )

    supported_extensions = {
        ".txt", ".pdf", ".docx", ".html", ".htm", ".csv"
    }

    all_documents = []

    for path in sorted(folder.iterdir()):
        if path.is_file() and path.suffix.lower() in supported_extensions:
            try:
                documents = load_document(path)
                all_documents.extend(documents)

                print(
                    f"Loaded {path.name}: "
                    f"{len(documents)} document(s)"
                )

            except Exception as error:
                print(f"Could not load {path.name}: {error}")

    return all_documents