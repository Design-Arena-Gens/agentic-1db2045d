from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..deps import get_db, get_current_user_id
from ..models import Product, Shop, ProductCategory
from ..schemas import ProductCreate, ProductOut

router = APIRouter(prefix="/products", tags=["products"]) 

@router.post("/", response_model=ProductOut)
def create_product(payload: ProductCreate, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    shop = db.query(Shop).get(payload.shop_id)
    if not shop or shop.owner_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to add product to this shop")
    product = Product(**payload.dict())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

@router.get("/", response_model=List[ProductOut])
def list_products(
    category: Optional[ProductCategory] = Query(None),
    q: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    district: Optional[str] = Query(None),
    taluka: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    from ..models import City, Shop as ShopModel
    query = db.query(Product).join(ShopModel).join(City)
    if category:
        query = query.filter(Product.category == category)
    if q:
        like = f"%{q}%"
        query = query.filter(Product.name.ilike(like) | Product.description.ilike(like) | Product.sku.ilike(like))
    if city:
        query = query.filter(City.name.ilike(f"%{city}%"))
    if state:
        query = query.filter(City.state.ilike(f"%{state}%"))
    if district:
        query = query.filter(City.district.ilike(f"%{district}%"))
    if taluka:
        query = query.filter(City.taluka.ilike(f"%{taluka}%"))
    return query.order_by(Product.created_at.desc()).all()
