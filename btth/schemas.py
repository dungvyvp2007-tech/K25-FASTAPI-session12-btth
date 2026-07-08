from pydantic import BaseModel, HttpUrl

# Schema chung chứa các trường dữ liệu cơ bản
class DocumentBase(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str


class DocumentCreate(DocumentBase):
    pass


class DocumentResponse(DocumentBase):
    id: int

    class Config:
        from_attributes = True 