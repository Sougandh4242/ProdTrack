from fastapi import FastAPI,Depends
from models import product
from database import SessionLocal,engine
from sqlalchemy.orm import Session
import database_models 
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS for React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return("Welcome to Our Home page")

products=[
    product(id=1, name="Laptop", price=800.00, quantity=10, description="A high-performance laptop"),
    product(id=2, name="Smartphone", price=500.00, quantity=25, description="A latest model smartphone"),
    product(id=3, name="Headphones", price=150.00, quantity=50, description="Noise-cancelling headphones"), 
    product(id=4, name="Monitor", price=300.00, quantity=15, description="4K UHD Monitor")
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



def init_db():
    db = SessionLocal()

    #Select count(*) from products
    count = db.query(database_models.Product).count()
    if count == 0:
        for prod in products:
            db.add(database_models.Product(**prod.model_dump()))
        db.commit()

init_db()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    
    # db.query()
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{product_id}")
def get_product_by_id(product_id: int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

@app.post("/products")
def add_prod(prod : product,db: Session = Depends(get_db)):
    db_prod = database_models.Product(**prod.model_dump())
    db.add(db_prod)
    db.commit()
    return prod

@app.put("/products/{id}")
def update_product(id:int,prod:product,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=prod.name
        db_product.description=prod.description
        db_product.price=prod.price
        db_product.quantity=prod.quantity
        db.commit()
        return {"product Updated Successfully",db_product}
    else:
        return {"error": "Product not found"}


#deleting
@app.delete("/products/{id}")
def del_prod(id:int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"product deleted Successfully"}
    else:
        return {"error": "Product not found"}  
    