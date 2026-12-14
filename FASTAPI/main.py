from fastapi import FastAPI
from models import Product
# create object
app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to Learning FAST API!"


products = [
    Product(id=1,name="Phone", description="Iphone High budget", price=89.9, quantity=10),
    Product(id=2,name="IPad", description="Costly", price=120,  quantity=1),
    Product(id=3,name="HeadPhone", description="cheaper than all gadegt", price=99, quantity=100),
    Product(id=4,name="Laptop", description="Gaming laptop", price=19, quantity=1)

]

@app.get("/products")
def get_all_products():
    return products


@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
           return product
    return "Product not found!"


@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

    
@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product Updated successfully!"

    return "No product found!"


@app.delete("/product{id}")
def delete_Product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return f"{products[i].name} is deleted successfully!"
    return "Product not found!"
