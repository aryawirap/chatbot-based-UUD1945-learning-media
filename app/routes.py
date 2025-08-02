# app/routes.py
from flask import Blueprint, render_template, request, jsonify
from .rag_core import get_rag_answer

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    """Menampilkan halaman beranda (landing page)."""
    return render_template('home.html')

@main_bp.route('/chat')
def chat():
    """Menampilkan halaman utama chatbot."""
    return render_template('chat.html')

@main_bp.route('/ask', methods=['POST'])
def ask():
    """Endpoint API untuk menerima pertanyaan dan mengembalikan jawaban."""
    data = request.get_json()
    question = data.get('question')

    if not question:
        return jsonify({"error": "Pertanyaan tidak boleh kosong."}), 400

    answer = get_rag_answer(question)
    return jsonify({'answer': answer})