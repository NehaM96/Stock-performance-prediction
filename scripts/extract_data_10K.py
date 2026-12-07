import os
from PyPDF2 import PdfReader
import pdfplumber
import re


def clean_text(text):
    """
    Cleans extracted text by removing unwanted characters, numbers, and symbols,
    keeping only alphabetic characters and spaces.
    """
    # Remove everything except alphabetic characters and spaces
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Replace multiple spaces/newlines with a single space
    text = re.sub(r'\s+', ' ', text)
    # Trim leading and trailing spaces
    text = text.strip()
    return text


def extract_pdfplumber(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for pg in pdf.pages:
            text += pg.extract_text() + " "
            a = pg.extract_text()
            print(a)
    return text



# Function to extract text from a PDF file
def extract_text_from_pdf(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text.strip()
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""


def process_and_save_reports(base_folder, output_folder):
    """
    Extracts text from PDF reports, cleans it, and writes the cleaned text into .txt files.
    Each brand will have a folder with one file per year.
    """
    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)

    for brand_folder in os.listdir(base_folder):
        brand_path = os.path.join(base_folder, brand_folder)
        if os.path.isdir(brand_path):
            brand = brand_folder.split('-')[0]

            for file in os.listdir(brand_path):
                if file.endswith(".pdf"):
                    year = file.split('.')[0]
                    pdf_path = os.path.join(brand_path, file)

                    print(f"Processing {brand} report for {year}...")

                    # Extract text from PDF
                    content = extract_pdfplumber(pdf_path)

                    if not content:
                        print(f"No text extracted from {file}. Skipping...")
                        continue

                    # Clean the extracted text
                    #cleaned_content = clean_text(content)

                    # Create a folder for the brand if it doesn't exist
                    brand_folder_path = os.path.join(output_folder, brand)
                    os.makedirs(brand_folder_path, exist_ok=True)

                    # Write the cleaned content to a .txt file
                    file_path = os.path.join(brand_folder_path, f"{year}.txt")
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(content)

                    print(f"Saved cleaned text for {brand} {year} to {file_path}")


# Main script
if __name__ == "__main__":
    base_folder = "../data"
    output_folder = "../data/cleaned_reports"
    process_and_save_reports(base_folder, output_folder)
    print(f"All files saved to {output_folder}")



