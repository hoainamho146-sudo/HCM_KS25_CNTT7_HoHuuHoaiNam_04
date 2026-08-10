from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas import StandardResponse, ProductCreate, ProductResponse
from services.product_service import create_product, get_all_products

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("", response_model=StandardResponse[ProductResponse], status_code=201)
def create_new_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    product = create_product(db, product_in)
    return StandardResponse(
        statusCode=201,
        error=None,
        message="Thêm sản phẩm thành công",
        data=product
    )

@router.get("", response_model=StandardResponse[List[ProductResponse]])
def read_products(db: Session = Depends(get_db)):
    products = get_all_products(db)
    return StandardResponse(
        statusCode=200,
        error=None,
        message="Lấy danh sách sản phẩm thành công",
        data=products
    )