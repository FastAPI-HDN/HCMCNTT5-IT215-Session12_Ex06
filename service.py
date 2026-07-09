from models import LearningDocumentModel
from sqlalchemy.orm import Session
from fastapi import HTTPException


# Lấy tất cả tài liệu
def get_documents_service(db: Session):

    try:
        return db.query(LearningDocumentModel).all()
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Thất bại: {e}"
        )


def new_documents(db: Session, data_req: dict):

    try:
        new_document = LearningDocumentModel(**data_req)

        db.add(new_document)
        db.commit()
        db.refresh(new_document)

        return new_document

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=f"Thất bại: {e}"
        )


def delete_document_service(db: Session, document_id: int):
    # 🔍 1. Tìm bản ghi
    target_document = db.query(LearningDocumentModel).filter(
        LearningDocumentModel.id == document_id
    ).first()

    if not target_document:
        return None


    deleted_data = {
        "id": target_document.id,
        "title": target_document.title
    }

    try:
        #  Thực hiện xóa
        db.delete(target_document)  
        db.commit() # Lưu thật xuống ổ cứng
        return deleted_data
        
    except Exception as e:
        db.rollback() # Hoàn tác nếu database nghẽn mạch
        raise e # Ném lỗi thô lên để tầng trên hứng