from flask import Flask, render_template, request
import os

from config import UPLOAD_FOLDER
from utils.pdf_loader import load_pdf
from utils.text_splitter import split_text
from utils.vector_store import create_vector_store
from utils.search import search_pdf
from utils.chatbot import get_chat_model

app = Flask(__name__)

# Store the vector database globally
vector_db = None

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    global vector_db

    # Check if PDF is uploaded
    if "pdf" not in request.files:
        return "No PDF file found."

    file = request.files["pdf"]

    # Check filename
    if file.filename == "":
        return "Please select a PDF."

    # Save PDF
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # Extract text
    text = load_pdf(filepath)

    # Split text into chunks
    chunks = split_text(text)

    # Create Vector Database
    vector_db = create_vector_store(chunks)

    return f"""
    <h2>PDF Uploaded Successfully ✅</h2>

    <p><b>Filename:</b> {file.filename}</p>

    <p><b>Total Characters:</b> {len(text)}</p>

    <p><b>Total Chunks:</b> {len(chunks)}</p>

    <p><b>Vector Database Created Successfully ✅</b></p>
    """

@app.route("/chat", methods=["POST"])
def chat():

    global vector_db

    if vector_db is None:
        return "Please upload a PDF first."

    question = request.form["question"]

    # Search similar chunks
    docs = search_pdf(vector_db, question)

    # Combine retrieved text
    context = "\n\n".join([doc.page_content for doc in docs])

    # Prompt
    prompt = f"""
You are a helpful PDF chatbot.

Answer ONLY using the information given in the PDF context.

If the answer is NOT available in the PDF context, reply exactly:

I couldn't find this information in the uploaded PDF.

Do not use your own knowledge.

PDF Context:
{context}

Question:
{question}
"""

    llm = get_chat_model()

    response = llm.invoke(prompt)

    return render_template(
        "index.html",
        answer=response.content
    )


if __name__ == "__main__":
    app.run(debug=True)