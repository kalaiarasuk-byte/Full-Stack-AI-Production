from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, set_tenant
from app.models import Document
from app.auth import get_current_user

router = APIRouter()


@router.get("/documents")
def get_documents(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    set_tenant(db, user.tenant_id)

    documents = db.query(Document).filter(
        Document.tenant_id == user.tenant_id
    ).all()

    return documents


@router.get("/documents/{document_id}")
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    set_tenant(db, user.tenant_id)

    document = db.query(Document).filter(
        Document.id == document_id,
        Document.tenant_id == user.tenant_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document