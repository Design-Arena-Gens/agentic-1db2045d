from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum, ForeignKey, Text, BigInteger, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from .database import Base

class UserRole(str, enum.Enum):
    customer = "customer"
    shop_owner = "shop_owner"
    admin = "admin"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone = Column(String(20), unique=True, index=True, nullable=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.customer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    shops = relationship("Shop", back_populates="owner")

class City(Base):
    __tablename__ = "cities"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    state = Column(String(120), nullable=False)
    district = Column(String(120), nullable=True)
    taluka = Column(String(120), nullable=True)

class Shop(Base):
    __tablename__ = "shops"
    id = Column(Integer, primary_key=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(200), nullable=False)
    city_id = Column(Integer, ForeignKey("cities.id"), nullable=False)
    address = Column(Text, nullable=True)
    phone = Column(String(20), nullable=True)
    whatsapp = Column(String(30), nullable=True)
    logo_url = Column(String(500), nullable=True)
    membership_status = Column(String(50), default="free", nullable=False)
    membership_started_at = Column(DateTime, nullable=True)
    membership_expires_at = Column(DateTime, nullable=True)
    verified = Column(Boolean, default=False)
    lat = Column(Float, nullable=True)
    lng = Column(Float, nullable=True)

    owner = relationship("User", back_populates="shops")
    city = relationship("City")
    products = relationship("Product", back_populates="shop")

class ProductCategory(str, enum.Enum):
    gold = "gold"
    silver = "silver"
    diamond = "diamond"
    platinum = "platinum"

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    shop_id = Column(Integer, ForeignKey("shops.id"), nullable=False)
    name = Column(String(200), nullable=False)
    sku = Column(String(100), unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)
    price_in_paise = Column(BigInteger, nullable=False)
    category = Column(Enum(ProductCategory), nullable=False)
    metal_purity_kt = Column(Integer, nullable=True)  # e.g., 22 for 22kt gold
    ar_model_url = Column(String(500), nullable=True)
    image_url = Column(String(500), nullable=True)
    in_stock = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    shop = relationship("Shop", back_populates="products")

class Favorite(Base):
    __tablename__ = "favorites"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)

class Inquiry(Base):
    __tablename__ = "inquiries"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    shop_id = Column(Integer, ForeignKey("shops.id"), nullable=True)
    name = Column(String(120), nullable=False)
    phone = Column(String(20), nullable=False)
    message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
