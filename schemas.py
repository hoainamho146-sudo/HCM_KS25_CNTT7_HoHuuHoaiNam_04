from pydantic import BaseModel, Field
from typing import Optional, Any, Generic, TypeVar

T = TypeVar('T')

class StandardResponse(BaseModel, Generic[T]):
    statusCode: int
    error: Optional[str] = None
    message: str
    data: Optional[T] = None


class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class ProductCreate(BaseModel):
    product_code: str = Field(..., min_length=4, max_length=10, description="Mã sản phẩm 4-10 ký tự")
    price: float = Field(..., gt=0, description="Giá sản phẩm phải lớn hơn 0")
    category_id: int = Field(..., description="Mã thể loại liên kết")

class ProductResponse(BaseModel):
    id: int
    product_code: str
    price: float
    category_id: int
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True