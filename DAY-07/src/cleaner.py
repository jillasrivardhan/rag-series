
import re

def normalize_whitespace(text: str) -> str:
    """
    Normalize spaces and excessive blank lines.
    """
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Replace multiple spaces/tabs with one space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces around line breaks
    lines = [line.strip() for line in text.split("\n")]

    # Remove repeated empty lines
    cleaned_lines = []
    previous_blank = False

    for line in lines:
        if line == "":
            if not previous_blank:
                cleaned_lines.append(line)
            previous_blank = True
        else:
            cleaned_lines.append(line)
            previous_blank = False

    return "\n".join(cleaned_lines).strip()

def remove_repeated_headers(
    text: str,
    headers: list[str]
) -> str:
    """
    Remove known recurring header/footer lines.
    """
    lines = text.split("\n")

    cleaned_lines = [
        line for line in lines
        if line.strip() not in headers
    ]

    return "\n".join(cleaned_lines)

def clean_text(text: str) -> str:
    """
    Main cleaning pipeline.
    """
    text = normalize_whitespace(text)

    text = remove_repeated_headers(
        text,
        headers=["COMPANY HANDBOOK - CONFIDENTIAL"]
    )

    text = normalize_whitespace(text)

    return text