from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Document, User
from app.schemas import DocumentCreate, DocumentRead

router = APIRouter(prefix="/documents", tags=["documents"])

DB = Annotated[Session, Depends(get_db)]


@router.post("", response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
def create_document(payload: DocumentCreate, db: DB) -> Document:
    # Week 1 only stores metadata. Real file upload arrives in Week 3.
    if db.get(User, payload.user_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")

    doc = Document(user_id=payload.user_id, filename=payload.filename)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


@router.get("", response_model=list[DocumentRead])
def list_documents(
    db: DB,
    user_id: int | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Document]:
    query = select(Document).order_by(Document.id).limit(limit).offset(offset)
    if user_id is not None:
        query = query.where(Document.user_id == user_id)
    return list(db.scalars(query))


@router.get("/{document_id}", response_model=DocumentRead)
def get_document(document_id: int, db: DB) -> Document:
    doc = db.get(Document, document_id)
    if doc is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Document not found")
    return doc


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(document_id: int, db: DB) -> Response:
    doc = db.get(Document, document_id)
    if doc is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Document not found")
    db.delete(doc)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
