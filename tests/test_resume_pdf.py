from io import BytesIO

import pytest
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject

from src.core.resume_pdf import extract_resume_text


def test_pdf_without_selectable_text_is_rejected():
    writer = PdfWriter()
    writer.add_blank_page(width=300, height=300)

    output = BytesIO()
    writer.write(output)

    with pytest.raises(ValueError, match="no selectable text"):
        extract_resume_text(output.getvalue())

def test_pdf_over_2mb_is_rejected():
    oversized_pdf = b"x" * (2 * 1024 * 1024 + 1)

    with pytest.raises(ValueError, match="2 MB or smaller"):
        extract_resume_text(oversized_pdf)

def test_extracts_text_from_pdf():
    writer = PdfWriter()
    page = writer.add_blank_page(width=300, height=300)

    page[NameObject("/Resources")] = DictionaryObject({
        NameObject("/Font"): DictionaryObject({
            NameObject("/F1"): DictionaryObject({
                NameObject("/Type"): NameObject("/Font"),
                NameObject("/Subtype"): NameObject("/Type1"),
                NameObject("/BaseFont"): NameObject("/Helvetica"),
            })
        })
    })

    content = DecodedStreamObject()
    content.set_data(b"BT /F1 12 Tf 20 260 Td (Python projects) Tj ET")
    page[NameObject("/Contents")] = writer._add_object(content)

    output = BytesIO()
    writer.write(output)

    assert extract_resume_text(output.getvalue()) == "Python projects"