# APIRouter: endpoint'leri gruplamak için | Depends: bağımlılık enjeksiyonu | HTTPException: hata döndürmek için
from fastapi import APIRouter, Depends, HTTPException

# Session: veritabanı oturumunun tipi
from sqlalchemy.orm import Session

# get_db: her istekte yeni bir DB oturumu açıp kapatan fonksiyon
from database import get_db

# Urun: veritabanı tablo modeli
from model import Urun

# Pydantic şemaları: gelen/giden veriyi doğrular
from schemas import UrunCreate, UrunUpdate, UrunYanit

# Tüm endpoint'ler /urunler ile başlar, Swagger'da "Ürünler" grubunda görünür
router = APIRouter(prefix="/urunler", tags=["Ürünler"])


# GET /urunler/ → veritabanındaki tüm ürünleri listeler (SELECT * FROM urunler)
@router.get("/", response_model=list[UrunYanit])
def listele(db: Session = Depends(get_db)):
    return db.query(Urun).all()


# GET /urunler/{urun_id} → ID'ye göre tek ürün getirir
# Bulunamazsa 404 hatası döner
@router.get("/{urun_id}", response_model=UrunYanit)
def getir(urun_id: int, db: Session = Depends(get_db)):
    urun = db.query(Urun).filter(Urun.uId == urun_id).first()
    if not urun:
        raise HTTPException(status_code=404, detail="Ürün bulunamadı")
    return urun


# POST /urunler/ → yeni ürün ekler, başarılıysa 201 döner
@router.post("/", response_model=UrunYanit, status_code=201)
def olustur(veri: UrunCreate, db: Session = Depends(get_db)):
    urun = Urun(**veri.model_dump())  # JSON verisini Urun modeline dönüştür
    db.add(urun)                      # oturuma ekle
    db.commit()                       # veritabanına kaydet
    db.refresh(urun)                  # veritabanından tekrar oku (id'yi almak için)
    return urun


# PUT /urunler/{urun_id} → mevcut ürünü günceller
@router.put("/{urun_id}", response_model=UrunYanit)
def guncelle(urun_id: int, veri: UrunUpdate, db: Session = Depends(get_db)):
    urun = db.query(Urun).filter(Urun.uId == urun_id).first()
    if not urun:
        raise HTTPException(status_code=404, detail="Ürün bulunamadı")
    # exclude_unset=True → sadece gönderilen alanları günceller, geri kalanına dokunmaz
    for alan, deger in veri.model_dump(exclude_unset=True).items():
        setattr(urun, alan, deger)    # örn: urun.ad = "yeni ad"
    db.commit()
    db.refresh(urun)
    return urun


# DELETE /urunler/{urun_id} → ürünü siler, başarılıysa 204 döner (içerik yok)
@router.delete("/{urun_id}", status_code=204)
def sil(urun_id: int, db: Session = Depends(get_db)):
    urun = db.query(Urun).filter(Urun.uId == urun_id).first()
    if not urun:
        raise HTTPException(status_code=404, detail="Ürün bulunamadı")
    db.delete(urun)
    db.commit()