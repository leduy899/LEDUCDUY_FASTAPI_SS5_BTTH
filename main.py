from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class ProductCreate(BaseModel):
    id: int
    name: str = Field(min_length=1)
    price: float = Field(gt=0)

@app.post("/products")
def create_product(product: ProductCreate):
    
    new_product = {
        "id": product.id,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)
    return new_product

@app.get("/products")
def get_products():
    return products

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
            return "Xóa thành công"
        
    return {"detail": "Product not found"}
