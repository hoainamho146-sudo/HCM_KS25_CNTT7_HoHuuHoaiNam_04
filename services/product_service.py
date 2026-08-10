from sqlalchemy.orm import Session, joinedload
from models.product import ProductModel
from models.category import CategoryModel
from schemas import ProductCreate
from fastapi import HTTPException, status

def create_product(db: Session, product_in: ProductCreate):
    cat = db.query(CategoryModel).filter(CategoryModel.id == product_in.category_id).first()
    if not cat:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã loại sản phẩm (category_id) không tồn tại"
        )
    
    existing = db.query(ProductModel).filter(ProductModel.product_code == product_in.product_code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã sản phẩm (product_code) đã tồn tại"
        )
    
    new_product = ProductModel(
        product_code=product_in.product_code,
        price=product_in.price,
        category_id=product_in.category_id
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_all_products(db: Session):
    return db.query(ProductModel).options(joinedload(ProductModel.category)).all()