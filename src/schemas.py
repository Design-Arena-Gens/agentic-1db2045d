from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from .models import UserRole, ProductCategory

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(min_length=8)
    role: UserRole = UserRole.customer

class UserOut(UserBase):
    id: int
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

class CityOut(BaseModel):
    id: int
    name: str
    state: str
    district: str | None = None
    taluka: str | None = None

    class Config:
        from_attributes = True

class ShopBase(BaseModel):
    name: str
    city_id: int
    address: Optional[str] = None
    phone: Optional[str] = None
    whatsapp: Optional[str] = None
    logo_url: Optional[str] = None
    membership_status: Optional[str] = "free"
    verified: bool = False
    lat: Optional[float] = None
    lng: Optional[float] = None

class ShopCreate(ShopBase):
    pass

class ShopOut(ShopBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    name: str
    sku: str
    description: Optional[str] = None
    price_in_paise: int
    category: ProductCategory
    metal_purity_kt: Optional[int] = None
    ar_model_url: Optional[str] = None
    image_url: Optional[str] = None
    in_stock: bool = True

class ProductCreate(ProductBase):
    shop_id: int

class ProductOut(ProductBase):
    id: int
    shop_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class InquiryCreate(BaseModel):
    user_id: Optional[int] = None
    product_id: Optional[int] = None
    shop_id: Optional[int] = None
    name: str
    phone: str
    message: Optional[str] = None

class InquiryOut(InquiryCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
