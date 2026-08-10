from sqlalchemy.orm import Session
from models.category import CategoryModel
from models.product import ProductModel
from fastapi import HTTPException, status

def delete_category_by_id(db: Session, category_id: int):
    cat = db.query(CategoryModel).filter(CategoryModel.id == category_id).first()
    if not cat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy loại sản phẩm với ID này"
        )
    
    has_products = db.query(ProductModel).filter(ProductModel.category_id == category_id).first()
    if has_products:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không thể xóa loại sản phẩm vì vẫn còn sản phẩm thuộc loại này"
        )
    
    db.delete(cat)
    db.commit()
    return True