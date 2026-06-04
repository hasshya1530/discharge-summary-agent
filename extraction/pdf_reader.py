import fitz
import pytesseract
from PIL import Image
import io


def read_pdf(pdf_path, start_page=0, end_page=None):

    doc = fitz.open(pdf_path)

    if end_page is None:
        end_page = len(doc)

    full_text = ""

    for page_num in range(start_page, end_page):

        page = doc[page_num]

        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

        img = Image.open(
            io.BytesIO(pix.tobytes("png"))
        )

        text = pytesseract.image_to_string(img)

        full_text += (
            f"\n\n--- PAGE {page_num+1} ---\n"
            + text
        )

    return full_text