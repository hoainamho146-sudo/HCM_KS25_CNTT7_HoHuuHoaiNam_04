from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException, RequestValidationError
from database import Base, engine
from routers.product_router import router as product_router
from routers.category_router import router as category_router

from models.category import CategoryModel
from models.product import ProductModel

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Store Management API")

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "error": exc.detail,
            "message": "Thao tác thất bại",
            "data": None
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "statusCode": 422,
            "error": str(exc.errors()),
            "message": "Dữ liệu không hợp lệ",
            "data": None
        }
    )

app.include_router(product_router)
app.include_router(category_router)

@app.get("/")
def root():
    return {"message": "Store Management API is running"}