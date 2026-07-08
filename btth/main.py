from fastapi import FastAPI, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
import models
from database import engine, get_db
from AccountService import DocumentService
import schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/documents", response_model=List[schemas.DocumentResponse], summary="Lấy toàn bộ tài liệu")
def get_documents(db: Session = Depends(get_db)):
    return DocumentService.get_all_documents(db)

@app.post("/documents", response_model=schemas.DocumentResponse, status_code=status.HTTP_201_CREATED, summary="Thêm tài liệu mới")
def create_document(document: schemas.DocumentCreate, db: Session = Depends(get_db)):
    return DocumentService.create_document(db, document)

@app.delete("/documents/{document_id}", summary="Xóa tài liệu theo ID")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    success = DocumentService.delete_document(db, document_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Không tìm thấy tài liệu có ID = {document_id}"
        )
    return {"message": f"Xóa thành công tài liệu có ID = {document_id}"}