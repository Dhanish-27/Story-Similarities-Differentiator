import os
from flask import Flask, render_template, request
import pdfplumber
import re
from difflib import unified_diff
from sentence_transformers import SentenceTransformer, util
model = SentenceTransformer('all-MiniLM-L6-v2')

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def get_semantic_similarity(text1, text2):
    emb1 = model.encode(text1, convert_to_tensor=True)
    emb2 = model.encode(text2, convert_to_tensor=True)
    similarity_score = util.cos_sim(emb1, emb2).item() * 100  # Convert to percentage
    return similarity_score
import difflib

def highlight_differences(text1, text2):
    lines1 = text1.splitlines()
    lines2 = text2.splitlines()
    
    html1, html2 = "", ""

    for line1, line2 in zip(lines1, lines2):
        s1 = difflib.ndiff(line1.split(), line2.split())
        s2 = difflib.ndiff(line2.split(), line1.split())

        html_line1 = ' '.join([f'<span style="background-color: #fbb;">{w[2:]}</span>' if w.startswith('- ') else w[2:] for w in s1 if not w.startswith('? ')])
        html_line2 = ' '.join([f'<span style="background-color: #fbb;">{w[2:]}</span>' if w.startswith('- ') else w[2:] for w in s2 if not w.startswith('? ')])

        html1 += html_line1 + "<br>"
        html2 += html_line2 + "<br>"

    return html1, html2

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file1 = request.files['pdf1']
        file2 = request.files['pdf2']

        if file1 and file2:
            path1 = os.path.join(app.config['UPLOAD_FOLDER'], file1.filename)
            path2 = os.path.join(app.config['UPLOAD_FOLDER'], file2.filename)
            file1.save(path1)
            file2.save(path2)

            text1 = extract_text_from_pdf(path1)
            text2 = extract_text_from_pdf(path2)

            pre1 = preprocess(text1)
            pre2 = preprocess(text2)

            similarity = get_semantic_similarity(pre1, pre2)

            html1, html2 = highlight_differences(text1, text2)

            return render_template('index.html', similarity=similarity, html1=html1, html2=html2)

    return render_template('index.html', similarity=None)

if __name__ == '__main__':
    app.run(debug=True)
