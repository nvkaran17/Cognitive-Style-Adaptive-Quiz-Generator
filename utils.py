import io
import os
import csv
from datetime import datetime


def extract_text_from_pdf(file_obj):
    # file_obj is a SpooledTemporaryFile from Streamlit
    try:
        import fitz  # PyMuPDF
    except ImportError as e:
        raise RuntimeError(f'PyMuPDF (fitz) is required to extract PDF text. Install with `pip install PyMuPDF`. Import error: {e}')
    
    try:
        file_bytes = file_obj.read()
        doc = fitz.open(stream=file_bytes, filetype='pdf')
        text = []
        for page in doc:
            text.append(page.get_text())
        doc.close()
        return "\n\n".join(text)
    except Exception as e:
        raise RuntimeError(f"Failed to extract PDF text: {e}")


def extract_text_from_docx(file_obj):
    """Extract text from a DOCX file."""
    try:
        from docx import Document
    except ImportError as e:
        raise RuntimeError(f'python-docx is required to extract DOCX text. Install with `pip install python-docx`. Import error: {e}')
    
    try:
        doc = Document(file_obj)
        text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)
        return "\n\n".join(text)
    except Exception as e:
        raise RuntimeError(f"Failed to extract DOCX text: {e}")


def save_feedback_csv(rows, out_dir=None):
    if out_dir is None:
        base_dir = os.path.dirname(__file__)
        out_dir = os.path.join(base_dir, 'data')
    os.makedirs(out_dir, exist_ok=True)
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    path = os.path.join(out_dir, f'feedback_{ts}.csv')
    keys = ['index','rating','comment','question']
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k,'') for k in keys})
    return path
