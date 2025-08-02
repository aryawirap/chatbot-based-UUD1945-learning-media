# UUD 1945 Constitution Chatbot

![UUD 1945 Chatbot](https://img.shields.io/badge/AI-Powered-blue) ![Flask](https://img.shields.io/badge/Flask-2.0+-green) ![LangChain](https://img.shields.io/badge/LangChain-Latest-orange) ![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.0-blue)

## 🌟 Overview

The UUD 1945 Constitution Chatbot is an educational tool designed to make learning about Indonesia's constitution more engaging and accessible. This project serves multiple purposes:

1. **Educational Resource**: A learning platform for understanding Indonesia's foundational legal document
2. **Chatbot Development Example**: A demonstration of modern RAG (Retrieval Augmented Generation) techniques
3. **Information Dissemination**: An innovative way to present constitutional information to the public

## 🚀 Features

- **AI-Powered Responses**: Utilizes OpenAI's GPT models to generate accurate, contextual answers
- **RAG Implementation**: Employs vector database for precise information retrieval
- **Modern UI/UX**: Sleek interface with animations built using TailwindCSS
- **Responsive Design**: Works seamlessly on both desktop and mobile devices
- **Markdown Support**: Renders formatted text for better readability
- **Chat Management**: Clear conversation history with confirmation dialog

## 💻 Technology Stack

- **Backend**: Python, Flask
- **AI/ML**: LangChain, OpenAI API, SentenceTransformers
- **Vector Database**: ChromaDB
- **Frontend**: HTML, JavaScript, TailwindCSS
- **Text Processing**: PDF extraction, text chunking

## 📋 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/chatbot-uud.git
   cd chatbot-uud
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv_rag
   # On Windows
   venv_rag\Scripts\activate
   # On macOS/Linux
   source venv_rag/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the root directory with:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. Build the vector database:
   ```bash
   python build_database.py
   ```

6. Run the application:
   ```bash
   python run.py
   ```

7. Open your browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## 🔍 How It Works

1. **Data Preparation**: The UUD 1945 constitution document is loaded from a PDF source
2. **Text Processing**: The document is split into manageable chunks
3. **Vector Embedding**: Text chunks are converted to vector embeddings
4. **Database Storage**: Embeddings are stored in a ChromaDB vector database
5. **Query Processing**: User questions are processed through the RAG pipeline
6. **Response Generation**: AI generates answers based on relevant retrieved context

## 📚 Data Source

The constitutional data used in this project is sourced from [JDIH Provinsi Bali](https://jdih.baliprov.go.id/), which provides open access to legal documents for public use. The UUD 1945 (Constitution of the Republic of Indonesia) is publicly available information intended for educational purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to submit pull requests or open issues to improve the chatbot's functionality or user experience.

## 📄 License

This project is open-source and available for educational purposes. The constitutional data is public information from the Republic of Indonesia.

## 🙏 Acknowledgements

- [JDIH Provinsi Bali](https://jdih.baliprov.go.id/) for providing access to the constitutional documents
- OpenAI for the language model capabilities
- LangChain for the RAG framework
- The Flask and Python communities for excellent documentation and resources
