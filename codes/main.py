# import pdfplumber

# def extract_text_from_pdf(pdf_path):
#     text = ""
#     with pdfplumber.open(pdf_path) as pdf:
#         for page in pdf.pages:
#             text += page.extract_text() or ""
#     return text

# import re

# def preprocess(text):
#     text = text.lower()
#     text = re.sub(r'[^a-zA-Z0-9\s]', '', text)  # Remove special characters
#     text = re.sub(r'\s+', ' ', text)  # Replace multiple spaces with one
#     return text.strip()

# from difflib import SequenceMatcher

# def compare_texts(text1, text2):
#     matcher = SequenceMatcher(None, text1, text2)
#     return matcher.ratio() * 100  # Percentage similarity


# from difflib import unified_diff

# def show_differences(text1, text2):
#     diff = unified_diff(text1.splitlines(), text2.splitlines(), lineterm='')
#     for line in diff:
#         print(line)


# def main(file1, file2):
#     text1 = extract_text_from_pdf(file1)
#     text2 = extract_text_from_pdf(file2)

#     clean1 = preprocess(text1)
#     clean2 = preprocess(text2)

#     similarity = compare_texts(clean1, clean2)
#     print(f"Similarity: {similarity:.2f}%")
#     print("\nDifferences:\n")
#     # show_differences(clean1, clean2)

# # Example usage:
# main("antony-and-cleopatra_PDF_FolgerShakespeare.pdf", "All-for-Love.pdf")


from sentence_transformers import SentenceTransformer, util

# Load pre-trained model
model = SentenceTransformer('all-MiniLM-L6-v2')  # Fast & accurate

def get_semantic_similarity(text1, text2):
    emb1 = model.encode(text1, convert_to_tensor=True)
    emb2 = model.encode(text2, convert_to_tensor=True)
    similarity_score = util.cos_sim(emb1, emb2).item() * 100  # Convert to percentage
    return similarity_score
text1 = "The boy was very happy and excited."
text2 = "The child felt joyful and thrilled."

score = get_semantic_similarity(text1, text2)
print(f"Semantic Similarity: {score:.2f}%")
