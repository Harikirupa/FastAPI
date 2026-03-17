from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product 
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return "Welcome to GoKart"

products=[
    Product(id=1,name="Socks",description="Winter Socks",price=399,quantity=10),
    Product(id=2,name="Toy",description="Thor",price=1299,quantity=2),
    Product(id=3,name="Milk",description="Arokiya",price=76,quantity=5)
]

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=session()

    count=db.query(database_models.Product).count

    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        
        db.commit()

init_db()

@app.get("/products")
def get_all_aproducts(db: Session = Depends(get_db)):
    db_products=db.query(database_models.Product).all()

    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    
    return "Product not found"

@app.post("/products")
def post_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated successfully"
    else:
        return "No Product found"

@app.delete("/products/{id}")
def delete_product_id(id: int, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    else:
        return "No Product found"