import json
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from src.database import Base
from src.models import City, User, UserRole, Shop, Product, ProductCategory
from src.security import hash_password

INDIA_CITIES = [
    {"name": "Mumbai", "state": "Maharashtra", "district": "Mumbai", "taluka": "Mumbai City"},
    {"name": "Pune", "state": "Maharashtra", "district": "Pune", "taluka": "Haveli"},
    {"name": "Delhi", "state": "Delhi", "district": "New Delhi", "taluka": "Chanakyapuri"},
    {"name": "Jaipur", "state": "Rajasthan", "district": "Jaipur", "taluka": "Jaipur"},
    {"name": "Chennai", "state": "Tamil Nadu", "district": "Chennai", "taluka": "Mylapore"},
    {"name": "Bengaluru", "state": "Karnataka", "district": "Bangalore Urban", "taluka": "Bangalore North"},
    {"name": "Hyderabad", "state": "Telangana", "district": "Hyderabad", "taluka": "Charminar"},
    {"name": "Ahmedabad", "state": "Gujarat", "district": "Ahmedabad", "taluka": "Daskroi"},
]

def seed(db: Session):
    if db.query(City).count() == 0:
        db.add_all([City(**c) for c in INDIA_CITIES])

    if db.query(User).count() == 0:
        admin = User(name="Admin", email="admin@jewelia.in", phone="9999999999", password_hash=hash_password("Admin@123"), role=UserRole.admin)
        owner = User(name="Owner One", email="owner@jewelia.in", phone="8888888888", password_hash=hash_password("Owner@123"), role=UserRole.shop_owner)
        customer = User(name="Customer One", email="customer@jewelia.in", phone="7777777777", password_hash=hash_password("Customer@123"), role=UserRole.customer)
        db.add_all([admin, owner, customer])
        db.flush()
        mumbai = db.query(City).filter_by(name="Mumbai").first()
        shop = Shop(owner_id=owner.id, name="Shree Jewels", city_id=mumbai.id, address="Zaveri Bazaar, Mumbai", phone="022-123456", whatsapp="+919999999999", verified=True)
        db.add(shop)
        db.flush()
        products = [
            Product(shop_id=shop.id, name="22kt Gold Necklace", sku="GOLDNECK001", description="Elegant 22kt gold necklace.", price_in_paise=15000000, category=ProductCategory.gold, metal_purity_kt=22, image_url="https://example.com/gold_necklace.jpg"),
            Product(shop_id=shop.id, name="Silver Anklet", sku="SILVANK001", description="Traditional silver anklet.", price_in_paise=250000, category=ProductCategory.silver, image_url="https://example.com/silver_anklet.jpg"),
        ]
        db.add_all(products)

    db.commit()

if __name__ == "__main__":
    engine = create_engine("sqlite:///./app.sqlite", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    from sqlalchemy.orm import sessionmaker
    SessionLocal = sessionmaker(bind=engine)
    with SessionLocal() as db:
        seed(db)
        print("Seed completed")
