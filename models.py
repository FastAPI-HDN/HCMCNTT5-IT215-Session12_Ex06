from database import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column


class LearningDocumentModel(Base):

    __tablename__ = "learning_documents"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(50))
    subject: Mapped[str] = mapped_column(String(50))
    document_type: Mapped[str] = mapped_column(String(50))
    file_url: Mapped[str] = mapped_column(String(50))