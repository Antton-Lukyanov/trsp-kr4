from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import get_db
from . import models

app = FastAPI(title='Product API')

@app.get('/products')
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.get('/products/{product_id}')
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail='Product not found')
    return product
