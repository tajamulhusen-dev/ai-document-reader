import os

from flask import (
    Blueprint,
    current_app,
    jsonify,
    request,
)

from src.database import db

from src.models.chat_message import ChatMessage
from src.models.document import Document

from src.services.llm_service import LLMService
from src.services.pdf_service import PDFService
from src.exceptions import LLMServiceError


documents_bp = Blueprint(
    "documents",
    __name__,
)

llm = LLMService()

@documents_bp.post("/upload")
def upload_document():
    result = None
    try:
        file = request.files.get("file")
        if not file:
            return jsonify({
                "error": "No file uploaded."
            }), 400

        result = PDFService.process_upload(
            file,
            current_app.config["UPLOAD_FOLDER"]
        )

        document = Document(
            original_filename=file.filename,
            text=result["text"]
        )

        db.session.add(document)
        db.session.commit()
        current_app.logger.info(
            f"Uploaded {file.filename}"
        )

        return jsonify({
            "document_id": document.id,
            "filename": document.original_filename,
            "pages": result["pages"],
            "text": document.text,
        })

    except Exception as e:
        db.session.rollback()
        current_app.logger.exception(e)
        return jsonify({
            "error": str(e)
        }), 500

    finally:
        if (result and result.get("filepath") and os.path.exists(result["filepath"])):
                os.remove(result["filepath"])


@documents_bp.get("/<int:document_id>")
def get_document(document_id):
    document = Document.query.get(document_id)
    if not document:
        return jsonify({
            "error": "Document not found."
        }), 404

    return jsonify({
        "document_id": document.id,
        "filename": document.original_filename,
        "text": document.text,
    })


@documents_bp.post("/<int:document_id>/ask")
def ask_question(document_id):
    try:
        document = Document.query.get(document_id)
        if not document:
            return jsonify({
                "error": "Document not found."
            }), 404

        body = request.get_json()
        question = body.get("question", "").strip()

        if not question:
            return jsonify({
                "error": "Question is required."
            }), 400

        answer = llm.ask(
            document.text,
            question
        )

        db.session.add(
            ChatMessage(
                document_id=document.id,
                role="user",
                message=question,
            )
        )

        db.session.add(
            ChatMessage(
                document_id=document.id,
                role="assistant",
                message=answer,
            )
        )

        db.session.commit()

        return jsonify({
            "answer": answer
        })

    except LLMServiceError as e:
        current_app.logger.exception(e)
        return jsonify({
            "error": "The AI service is temporarily unavailable. Please try again later."
        }), 503


@documents_bp.get("/<int:document_id>/history")
def history(document_id):
    history = (
        ChatMessage.query
        .filter_by(
            document_id=document_id
        )
        .order_by(
            ChatMessage.created_at
        )
        .all()
    )

    return jsonify([
        {
            "role": message.role,
            "content": message.message,
        }
        for message in history
    ])