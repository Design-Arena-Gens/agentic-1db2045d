from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..deps import get_db, get_current_user_id
from ..models import Shop, City, User
from ..schemas import ShopCreate, ShopOut, CityOut

router = APIRouter(prefix="/shops", tags=["shops"]) 

@router.get("/cities", response_model=List[CityOut])
def list_cities(state: Optional[str] = None, district: Optional[str] = None, taluka: Optional[str] = None, q: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(City)
    if state:
        query = query.filter(City.state.ilike(f"%{state}%"))
    if district:
        query = query.filter(City.district.ilike(f"%{district}%"))
    if taluka:
        query = query.filter(City.taluka.ilike(f"%{taluka}%"))
    if q:
        query = query.filter(City.name.ilike(f"%{q}%"))
    return query.order_by(City.state, City.name).all()

@router.post("/", response_model=ShopOut)
def create_shop(payload: ShopCreate, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    owner = db.query(User).get(user_id)
    if not owner:
        raise HTTPException(status_code=404, detail="Owner not found")
    shop = Shop(owner_id=user_id, **payload.dict())
    db.add(shop)
    db.commit()
    db.refresh(shop)
    return shop

@router.get("/", response_model=List[ShopOut])
def list_shops(
    state: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    district: Optional[str] = Query(None),
    taluka: Optional[str] = Query(None),
    verified: Optional[bool] = Query(None),
    db: Session = Depends(get_db),
):
    q = db.query(Shop).join(City)
    if state:
        q = q.filter(City.state.ilike(f"%{state}%"))
    if city:
        q = q.filter(City.name.ilike(f"%{city}%"))
    if district:
        q = q.filter(City.district.ilike(f"%{district}%"))
    if taluka:
        q = q.filter(City.taluka.ilike(f"%{taluka}%"))
    if verified is not None:
        q = q.filter(Shop.verified == verified)
    return q.all()
