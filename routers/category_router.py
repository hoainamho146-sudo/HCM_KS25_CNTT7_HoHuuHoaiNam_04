from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas import StandardResponse
from services.category_service import delete_category_by_id

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.delete("/{id}", response_model=StandardResponse[None])
def delete_category(id: int, db: Session = Depends(get_db)):
    delete_category_by_id(db, id)
    return StandardResponse(
        statusCode=200,
        error=None,
        message="Xóa loại sản phẩm thành công",
        data=None
    )