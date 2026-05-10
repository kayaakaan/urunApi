from pydantic import BaseModel

# Yeni ürün oluştururken gelen veriyi doğrula
class UrunCreate(BaseModel):
    uAd: str 
    uFiyat: float
    uStok: int

# Ürün güncellerken gelen veriyi doğrula
class UrunUpdate(BaseModel):
    uAd: str | None = None 
    uFiyat: float | None = None
    uStok: int | None = None

# API'den dönen ürün verisinin şekli (id dahil)
class UrunYanit(UrunCreate):
    uId: int

    class Config:
        from_attributes = True  # SQLAlchemy modellerini Pydantic modellerine dönüştürmeyi sağlar