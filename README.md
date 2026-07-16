# AI Document Reader

An AI-powered document reader built with **React** and **Flask** that allows users to upload PDF documents, extract their text, and ask questions about the document using Google's Gemini LLM.

---

## Features

* Upload PDF documents
* Extract text from uploaded PDFs
* Display extracted text
* Ask questions about the uploaded document
* AI-generated answers using the Gemini API
* Maintain chat history for each document
* Error handling and application logging
* RESTful API design
* Environment variable support

---

## Tech Stack

### Frontend

* React
* TypeScript
* Axios
* CSS

### Backend

* Python
* Flask
* SQLAlchemy
* SQLite
* PyPDF
* Google Gemini API

---

## Project Structure

```text
ai-document-reader/
│
├── backend/
│   ├── src/
│   ├── uploads/
│   ├── logs/
│   ├── run.py
│   ├── requirements.txt
│   └── .env.sample
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── .env.sample
│
└── README.md
```

---

## Setup

### Backend

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt

cp .env.sample .env
```

Update the `.env` file with your Gemini API key.

Run the backend:

```bash
python run.py
```

---

### Frontend

```bash
cd frontend

npm install

cp .env.sample .env

npm run dev
```

---

## Environment Variables

Sample environment files are provided for both the frontend and backend.

### Backend

Copy the sample file:

```bash
cp .env.sample .env
```

Update the `.env` file with your own **Gemini API key** before running the application.

### Frontend

Copy the sample file:

```bash
cp .env.sample .env
```

Update the API URL if your backend is running on a different host or port.

Refer to the provided `.env.sample` files for all available configuration options.


---

## API Endpoints

| Method | Endpoint                  | Description                       |
| ------ | ------------------------- | --------------------------------- |
| POST   | `/documents/upload`       | Upload a PDF and extract text     |
| GET    | `/documents/<id>`         | Retrieve document details         |
| POST   | `/documents/<id>/ask`     | Ask a question about the document |
| GET    | `/documents/<id>/history` | Retrieve chat history             |
| GET    | `/health-check`           | Health check                      |
| GET    | `/`                       | Home endpoint                     |

---

## Error Handling

The application includes centralized error handling for:

* Invalid routes (404)
* Invalid HTTP methods (405)
* File size limit exceeded (413)
* Unexpected server errors (500)
* AI service availability errors

---

## Logging

Application logs are recorded on the backend to assist with debugging and monitoring.

---

## Sample Workflow

1. Upload a PDF document.
2. The backend extracts the document text.
3. The extracted text is stored in the database.
4. The temporary uploaded PDF is removed after processing.
5. Users can ask questions related to the document.
6. Gemini generates answers based only on the extracted document text.
7. Chat history is stored for the uploaded document.

---

## Current Approach

This project uses the extracted text from the uploaded document directly as context for the LLM. For smaller documents, this approach is simple, easy to understand, and sufficient for demonstrating document-based question answering.

---

## Future Improvements

Possible enhancements include:

* Implement **Retrieval-Augmented Generation (RAG)** by splitting documents into chunks, generating embeddings, and retrieving only the most relevant sections before sending them to the LLM. This would improve scalability and answer quality for large documents.
* Add OCR support for scanned PDFs.
* Support multiple document uploads.
* Store document embeddings in a vector database for semantic search.
* Stream AI responses for a better user experience.
* Add user authentication and document ownership.
* Deploy the application to Azure, AWS, or another cloud platform.

---

## Screenshots

Example screenshots to include:

* Home page
* PDF uploaded successfully
* Extracted text view
* AI question and answer
* Chat history
* Unknown question showing the fallback response

---

## License

This project was developed as part of a technical assignment for demonstration and evaluation purposes.
