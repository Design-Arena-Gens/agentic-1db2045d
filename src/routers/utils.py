from fastapi import APIRouter

router = APIRouter(prefix="/utils", tags=["utils"]) 

@router.get("/whatsapp_link")
def whatsapp_link(phone: str, text: str = "Hello from JEWELIA"):
    phone_sanitized = ''.join([c for c in phone if c.isdigit() or c == '+']).lstrip('+')
    return {
        "link": f"https://wa.me/{phone_sanitized}?text={text.replace(' ', '%20')}"
    }
