from fastapi import FastAPI, status, HTTPException, Depends, Request
from pydantic import Field, field_validator, BaseModel
from database import Base, get_db, Engine
from models import LearningDocumentModel
from sqlalchemy.orm import Session
import service as sv
app = FastAPI()


Base.metadata.create_all(bind=Engine)

# thiết lập class pydantic validate dữ liệu đầu vào


class LearningDocumentCreate(BaseModel):
    title: str = Field(min_length=3, description="Tên tài liệu hợp lí")
    subject: str = Field(min_length=3, description="Tên môn học hợp lí")
    document_type: str = Field(
        min_length=3, description="Loại tài liệu hợp lí")
    file_url: str = Field(
        min_length=3, description="Đường dẫn tài liệu hợp lí")


# ================ API ENDPOINT =======================
@app.get('/documents', status_code=status.HTTP_200_OK)
async def get_documents_route(db: Session = Depends(get_db)):

    result = sv.get_documents_service(db)

    return {
        "message": "Lấy dữ liệu thành công",
        "data": result
    }


# Thêm tài liệu mới
@app.post('/documents', status_code=status.HTTP_201_CREATED)
async def new_document_route(data_req: LearningDocumentCreate, db: Session = Depends(get_db)):

    result = sv.new_documents(db=db, data_req=data_req.model_dump())

    return {
        "message": "Thêm tài liệu mới thành công",
        "data": result
    }


# xóa tài liệu
@app.delete("/documents/{document_id}", status_code=status.HTTP_200_OK)
def delete_document_route(document_id: int, db: Session = Depends(get_db)):
    try:

        result = sv.delete_document_service(db=db, document_id=document_id)

        if result is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Không tìm thấy tài liệu có id {document_id}"
            )

        return {
            "message": "Xóa tài liệu thành công",
            "data": result
        }
    except HTTPException:
        raise
    # 👈 (4) Tầng lọc 2: Hứng tất cả các lỗi lạ khác (như sập nguồn database, lỗi code...)
    except Exception as e:
        # Hứng các lỗi hệ thống (như lỗi database từ lệnh raise e của Service) và dịch thành 400 hoặc 500
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Thao tác thất bại: {str(e)}"
        )