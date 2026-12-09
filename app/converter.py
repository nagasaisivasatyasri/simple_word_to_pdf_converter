
import subprocess
import os

LIBREOFFICE_PATH = r"C:\Users\nagas\LibreOffice\program\soffice.exe"


def convert_word_to_pdf(input_file, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    command = [
        LIBREOFFICE_PATH,
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        output_folder,
        input_file
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise Exception(result.stderr)

    filename = os.path.splitext(
        os.path.basename(input_file)
    )[0] + ".pdf"

    pdf_path = os.path.join(output_folder, filename)

    if not os.path.exists(pdf_path):
        raise Exception("PDF conversion failed.")

    return pdf_path
