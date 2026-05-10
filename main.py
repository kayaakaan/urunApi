# FastAPI: web framework'ün kendisi
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles  # HTML/CSS/JS dosyalarını sunmak için
from fastapi.responses import RedirectResponse  # Ana sayfayı login'e yönlendirmek için

# Base: tüm modellerin ana sınıfı | engine: veritabanı bağlantısı
from database import Base, engine

# Router'lar: endpoint grupları
from routers import urunler
from routers import auth

# Uygulama başlarken veritabanında tablolar yoksa otomatik oluşturur
Base.metadata.create_all(bind=engine)

# FastAPI uygulamasını oluştur
app = FastAPI(
    title="Ürün Yönetim API",   # Swagger'da görünen başlık
    version="1.0"                # API versiyonu
)

# /static klasöründeki HTML/CSS/JS dosyalarını dışarıya aç
app.mount("/static", StaticFiles(directory="static"), name="static")

# urunler ve auth router'larını uygulamaya bağla
app.include_router(urunler.router)
app.include_router(auth.router)

# Ana sayfaya gidince login sayfasına yönlendir
@app.get("/")
def ana_sayfa():
    return RedirectResponse(url="/static/login.html")