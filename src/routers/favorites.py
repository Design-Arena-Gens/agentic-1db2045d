from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..deps import get_db, get_current_user_id
from ..models import Favorite, Product

router = APIRouter(prefix="/favorites", tags=["favorites"]) 

@router.post("/{product_id}")
def add_favorite(product_id: int, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    product = db.query(Product).get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    exists = db.query(Favorite).filter_by(user_id=user_id, product_id=product_id).first()
    if exists:
        return {"status": "exists"}
    fav = Favorite(user_id=user_id, product_id=product_id)
    db.add(fav)
    db.commit()
    return {"status": "added"}

@router.delete("/{product_id}")
def remove_favorite(product_id: int, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    fav = db.query(Favorite).filter_by(user_id=user_id, product_id=product_id).first()
    if not fav:
        raise HTTPException(status_code=404, detail="Favorite not found")
    db.delete(fav)
    db.commit()
    return {"status": "removed"}

@router.get("/", response_model=List[int])
def list_favorites(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    ids = db.query(Favorite.product_id).filter_by(user_id=user_id).all()
    return [i[0] for i in ids]
