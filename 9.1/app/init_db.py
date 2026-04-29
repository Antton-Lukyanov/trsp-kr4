from .database import SessionLocal
from . import models

def init_db():
    db = SessionLocal()
    try:
        if db.query(models.Product).count() == 0:
            products = [
                models.Product(title='Laptop', price=999.99, count=10),
                models.Product(title='Mouse', price=29.99, count=50),
            ]
            for p in products:
                db.add(p)
            db.commit()
            print('Products added successfully!')
        else:
            print('Products already exist.')
    finally:
        db.close()

if __name__ == '__main__':
    init_db()
