from sqlalchemy import Column, Integer, String, Float
from database import Base


# "urunler" adında bir veritabanı tablosu tanımları
class Urun(Base):
    __tablename__ = "urunler" # Tablo adı

    uId = Column(Integer, primary_key=True, index=True) # Birincil anahtar
    uAd = Column(String(100), nullable=False) # Ürün adı 
    uFiyat = Column(Float, nullable=False) # Ürün fiyatı
    uStok = Column(Integer, nullable=False) # Ürün stok miktarı