from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["Auth"])

# Giriş için gelen veri şeması
class LoginSchema(BaseModel):
    kullanici_adi: str
    sifre: str

# Basit sabit yönetici bilgileri (gerçek projede veritabanından gelir)
ADMIN_KULLANICI = "admin"
ADMIN_SIFRE = "admin123"

# POST /auth/login → kullanıcı adı ve şifre doğruysa token döner
@router.post("/login")
def login(veri: LoginSchema):
    if veri.kullanici_adi != ADMIN_KULLANICI or veri.sifre != ADMIN_SIFRE:
        raise HTTPException(status_code=401, detail="Kullanıcı adı veya şifre hatalı")
    # Basit bir token döndür (gerçek projede JWT kullanılır)
    return {"token": "apiadmin-token-2024", "mesaj": "Giriş başarılı"}
