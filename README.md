# Book Difference

A tool for comparing two PDF books by extracting text, calculating semantic similarity, and highlighting differences. It includes both a command-line script and a web-based Flask application for easy comparison.

## Description

This project allows users to compare the content of two PDF books. It extracts text from PDFs, preprocesses it, computes semantic similarity using sentence transformers, and provides a visual comparison of differences. The web app enables uploading PDFs and viewing results in a browser.

## Features

- **PDF Text Extraction**: Uses `pdfplumber` to extract text from PDF files.
- **Text Preprocessing**: Cleans text by lowercasing, removing special characters, and normalizing spaces.
- **Semantic Similarity**: Calculates similarity using Sentence Transformers (all-MiniLM-L6-v2 model).
- **Difference Highlighting**: Highlights differences between texts using `difflib`.
- **Web Interface**: Flask-based web app for uploading PDFs and viewing comparisons.
- **Command-Line Script**: Standalone Python script for direct comparison.

## Installation

1. Ensure you have Python 3.7+ installed.
2. Clone or download the project to your local machine.
3. Install the required dependencies:

   ```bash
   pip install flask pdfplumber sentence-transformers
   ```

   Note: `sentence-transformers` may require additional dependencies like PyTorch. Install them if prompted.

## Usage

### Command-Line Script

Run the script in `codes/main.py` to compare two PDFs directly:

```python
from sentence_transformers import SentenceTransformer, util
import pdfplumber
import re

# Load model and define functions (as in main.py)

# Example usage
text1 = extract_text_from_pdf("path/to/book1.pdf")
text2 = extract_text_from_pdf("path/to/book2.pdf")
pre1 = preprocess(text1)
pre2 = preprocess(text2)
similarity = get_semantic_similarity(pre1, pre2)
print(f"Semantic Similarity: {similarity:.2f}%")
```

Replace `"path/to/book1.pdf"` and `"path/to/book2.pdf"` with actual file paths. Sample PDFs are provided in `codes/` and `flask/uploads/`.

### Web Application

1. Navigate to the `flask/` directory.
2. Run the Flask app:

   ```bash
   python app.py
   ```

3. Open your browser and go to `http://127.0.0.1:5000/`.
4. Upload two PDF files using the form.
5. View the similarity percentage and highlighted differences side-by-side.

## Dependencies

- `flask`: Web framework for the application.
- `pdfplumber`: PDF text extraction.
- `sentence-transformers`: Semantic similarity calculation.
- `difflib`: Difference highlighting (built-in Python module).
- `re`: Regular expressions for preprocessing (built-in).
- `os`: File operations (built-in).

## Notes

- Sample PDF files (`All-for-Love.pdf` and `antony-and-cleopatra_PDF_FolgerShakespeare.pdf`) are included for testing.
- The web app saves uploaded files to `flask/uploads/`.
- Ensure PDFs are text-based; scanned images may not extract well.
- For large PDFs, processing may take time due to model encoding.

## Contributing

Feel free to submit issues or pull requests for improvements. Ensure code follows Python best practices.

## License

This project is open-source. Use at your own risk.
