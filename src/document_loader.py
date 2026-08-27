from pathlib import Path
from pypdf import PdfReader
import fitz
import pytesseract
from PIL import Image
import io


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def load_document(file_path):

    path = Path(file_path)

    # TXT
    if path.suffix.lower() == ".txt":
        return path.read_text(encoding="utf-8")

    # PDF
    if path.suffix.lower() == ".pdf":

        # Cache file
        cache_dir = Path("data/processed")
        cache_dir.mkdir(parents=True, exist_ok=True)

        cache_file = cache_dir / f"{path.stem}.txt"

        # If OCR was already done
        if cache_file.exists():

            print("⚡ Loading cached OCR text...")

            return cache_file.read_text(
                encoding="utf-8"
            )

        # Try normal PDF extraction
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        if len(text.strip()) > 100:
            cache_file.write_text(
                text,
                encoding="utf-8"
            )

            return text

        # OCR
        print("🔎 No text layer found. Running OCR...")

        pdf = fitz.open(file_path)

        ocr_text = []

        for page_number, page in enumerate(pdf):

            print(
                f"   OCR page {page_number + 1}/{len(pdf)}..."
            )

            pix = page.get_pixmap(
                matrix=fitz.Matrix(2, 2)
            )

            image = Image.open(
                io.BytesIO(
                    pix.tobytes("png")
                )
            )

            page_text = pytesseract.image_to_string(
                image
            )

            ocr_text.append(page_text)

        pdf.close()

        final_text = "\n\n".join(
            ocr_text
        )

        # SAVE OCR RESULT
        cache_file.write_text(
            final_text,
            encoding="utf-8"
        )

        print(
            f"💾 OCR saved to: {cache_file}"
        )

        return final_text

    raise ValueError(
        "Only TXT and PDF files are supported."
    )


def load_study_material(folder):

    folder = Path(folder)

    documents = []

    for file in folder.iterdir():

        if file.suffix.lower() in [
            ".txt",
            ".pdf"
        ]:

            print(
                f"📄 Loading: {file.name}"
            )

            text = load_document(file)

            documents.append(text)

    return "\n\n".join(documents)