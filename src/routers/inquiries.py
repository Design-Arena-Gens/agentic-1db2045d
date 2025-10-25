from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..deps import get_db
from ..models import Inquiry
from ..schemas import InquiryCreate, InquiryOut

router = APIRouter(prefix="/inquiries", tags=["inquiries"]) 

@router.post("/", response_model=InquiryOut)
def create_inquiry(payload: InquiryCreate, db: Session = Depends(get_db)):
    inquiry = Inquiry(**payload.dict())
    db.add(inquiry)
    db.commit()
    db.refresh(inquiry)
    return inquiry
