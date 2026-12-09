
from pathlib import Path

from pypdf import PdfReader
from docx import Document
from bs4 import BeautifulSoup


def make_document(text, source, **metadata):
    return {
        "page_content": text.strip(),
        "metadata": {
            "source": str(source),
            **metadata
        }
    }


def parse_txt(path):
    text = path.read_text(encoding="utf-8")

    if not text.strip():
        return []

    return [
        make_document(
            text,
            path,
            type="txt"
        )
    ]


def parse_pdf(path):
    reader = PdfReader(str(path))
    documents = []

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                make_document(
                    text,
                    path,
                    type="pdf",
                    page=page_number
                )
            )

    return documents


def parse_docx(path):
    word_doc = Document(str(path))
    sections = []

    for paragraph in word_doc.paragraphs:
        text = paragraph.text.strip()

        if text:
            sections.append(text)

    for table_number, table in enumerate(
        word_doc.tables,
        start=1
    ):
        sections.append(f"Table {table_number}:")

        for row in table.rows:
            cells = [
                cell.text.strip().replace("\n", " ")
                for cell in row.cells
            ]
            sections.append(" | ".join(cells))

    text = "\n".join(sections)

    if not text.strip():
        return []

    return [
        make_document(
            text,
            path,
            type="docx"
        )
    ]


def parse_html(path):
    html = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")

    for element in soup([
        "script",
        "style",
        "noscript",
        "nav",
        "footer"
    ]):
        element.decompose()

    text = soup.get_text(
        separator="\n",
        strip=True
    )

    if not text.strip():
        return []

    return [
        make_document(
            text,
            path,
            type="html"
        )
    ]


def parse_document(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    parsers = {
        ".txt": parse_txt,
        ".pdf": parse_pdf,
        ".docx": parse_docx,
        ".html": parse_html,
        ".htm": parse_html
    }

    parser = parsers.get(path.suffix.lower())

    if parser is None:
        raise ValueError(
            f"Unsupported file type: {path.suffix}"
        )

    return parser(path)


def parse_folder(folder_path):
    folder = Path(folder_path)

    if not folder.is_dir():
        raise NotADirectoryError(
            f"Folder not found: {folder}"
        )

    supported_extensions = {
        ".txt", ".pdf", ".docx", ".html", ".htm"
    }

    all_documents = []

    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue

        if path.suffix.lower() not in supported_extensions:
            continue

        try:
            documents = parse_document(path)
            all_documents.extend(documents)

            print(
                f"Parsed {path.name}: "
                f"{len(documents)} document(s)"
            )

        except Exception as error:
            print(
                f"Failed to parse {path.name}: {error}"
            )

    return all_documents
