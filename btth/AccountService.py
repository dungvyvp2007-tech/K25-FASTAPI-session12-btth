from sqlalchemy.orm import Session
import models
import schemas

class DocumentService:
    @staticmethod
    def get_all_documents(db: Session):
        return db.query(models.Document).all()

    @staticmethod
    def create_document(db: Session, doc_data: schemas.DocumentCreate):
        db_document = models.Document(
            title=doc_data.title,
            subject=doc_data.subject,
            document_type=doc_data.document_type,
            file_url=doc_data.file_url
        )
        db.add(db_document)
        db.commit()
        db.refresh(db_document)
        return db_document

    @staticmethod
    def delete_document(db: Session, document_id: int):
        db_document = db.query(models.Document).filter(models.Document.id == document_id).first()
        if db_document:
            db.delete(db_document)
            db.commit()
            return True
        return False