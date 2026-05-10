from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from dotenv import load_dotenv
import os

# .env dosyasındaki değişkenleri yükle
load_dotenv()

# Bağlantı URL'sini .env'den okunan bilgilere göre oluştur
DATABASE_URL = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

# Veritabanına bağlantı motoru oluştur
engine = create_engine(DATABASE_URL)

# Her istek için kullanılacak oturum (session) fabrikası
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Tüm modellerin miras alacağı temel sınıf
class Base(DeclarativeBase):
    pass

# Her API istediğinde bir DB oturumu aç, istek bitince kapat
def get_db():
    db = SessionLocal()
    try:
        yield db # oturumu endpoint'e ver
    finally:
        db.close() # hata olsa bile oturumu kapat