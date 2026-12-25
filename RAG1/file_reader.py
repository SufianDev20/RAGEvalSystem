from pymupdf import open
import re
from typing import List
from pathlib import Path


def extract_paragraphs(pdf_path: str | Path) -> List[str]:
    """
       Function takes a pdf path and returns an array of strings which are the paragraphs.

    Args:
        pdf_path (str | Path): contains a path to pdf file.

    Returns:
        List[Str]: Returns a list of array containing strings.
    """
    doc = open(pdf_path)
    paragraph = []

    for page in doc:
        # get blocks from the page
        block = page.get_text("blocks")

        # Sort the blocks from top to bottom
        blocks = sorted(block, key=lambda b: (b[1], b[0]))

        for block in blocks:
            text = block[4]
            # Replace line breaks inside a paragraph
            text = re.sub(r"\r+", " ", text).strip()

            if text:
                paragraph.append(text)

    return paragraph
