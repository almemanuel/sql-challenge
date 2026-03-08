from database import SessionLocal
from models import Product

def get_product_by_id(product_id: int):
    with SessionLocal() as session:
        return session.get(Product, product_id)