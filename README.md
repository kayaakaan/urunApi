# Ürün Yönetim API Projesi

FastAPI + MySQL ile yazılmış, basit bir ürün yönetim sistemi.  
Hem REST API hem de kullanıcı arayüzü (web paneli) içerir.

---

## Projeyi Başlatma

```bash
# 1. Proje klasörüne git
cd /home/ubuntu/ApiProje

# 2. Sanal ortamı aktif et (her terminal açışında bir kez)
source venv/bin/activate

# 3. Sunucuyu başlat
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

> `--reload` → kod değişince sunucu otomatik yeniden başlar  
> `--host 0.0.0.0` → dışarıdan (internet üzerinden) erişime açar

---

## Erişim Adresleri

| Sayfa | URL |
|---|---|
| Giriş paneli | `http://98.87.224.167:8000` |
| Web arayüzü | `http://98.87.224.167:8000/static/index.html` |
| Swagger (API test) | `http://98.87.224.167:8000/docs` |
| ReDoc (API dok.) | `http://98.87.224.167:8000/redoc` |

**Giriş bilgileri:**
- Kullanıcı adı: `admin`
- Şifre: `admin123`

---

## Proje Yapısı

```
ApiProje/
│
├── main.py              → Uygulamanın başlangıç noktası
├── database.py          → MySQL bağlantısı ve DB oturumu
├── model.py             → Veritabanı tablo tanımları (SQLAlchemy)
├── schemas.py           → Gelen/giden veri şemaları (Pydantic)
├── requirements.txt     → Gerekli Python paketleri
├── .env                 → Veritabanı bağlantı bilgileri (gizli)
│
├── routers/
│   ├── urunler.py       → Ürün CRUD endpoint'leri
│   └── auth.py          → Giriş (login) endpoint'i
│
├── static/
│   ├── login.html       → Giriş sayfası
│   └── index.html       → Ürün yönetim paneli
│
├── apis.md              → API endpoint dokümantasyonu
└── README.md            → Bu dosya
```

---

## Dosyalar Ne İş Yapıyor?

### `main.py`
Uygulamanın kalbi. Şunları yapar:
- FastAPI uygulamasını oluşturur
- `/static` klasörünü dışarıya açar (HTML dosyaları buradan sunulur)
- `urunler` ve `auth` router'larını bağlar
- Uygulama başlarken veritabanı tablolarını otomatik oluşturur
- Ana sayfaya (`/`) gidince login sayfasına yönlendirir

### `database.py`
MySQL veritabanına bağlantıyı kurar:
- `.env` dosyasındaki bilgileri okur
- SQLAlchemy engine ve session oluşturur
- `get_db()` fonksiyonu: her API isteğinde DB oturumu açar, istek bitince kapatır

### `model.py`
Veritabanı tablosunu Python sınıfı olarak tanımlar:
```
urunler tablosu:
  uId     → otomatik artan ID (primary key)
  uAd     → ürün adı (string, zorunlu)
  uFiyat  → fiyat (float, zorunlu)
  uStok   → stok adedi (integer, zorunlu)
```

### `schemas.py`
API'ye gelen ve API'den dönen verinin şeklini tanımlar:
- `UrunCreate` → yeni ürün eklerken gelen veri
- `UrunUpdate` → ürün güncellerken gelen veri (tüm alanlar opsiyonel)
- `UrunYanit` → API'den dönen ürün verisi (id dahil)

### `routers/urunler.py`
Ürünlerle ilgili tüm endpoint'ler burada:

| Method | Yol | Ne yapar |
|---|---|---|
| GET | `/urunler/` | Tüm ürünleri listeler |
| GET | `/urunler/{id}` | Tek ürün getirir |
| POST | `/urunler/` | Yeni ürün ekler |
| PUT | `/urunler/{id}` | Ürün günceller |
| DELETE | `/urunler/{id}` | Ürün siler |

### `routers/auth.py`
Giriş işlemini yönetir:

| Method | Yol | Ne yapar |
|---|---|---|
| POST | `/auth/login` | Kullanıcı adı/şifre doğrular, token döner |

### `static/login.html`
Giriş sayfası. Şunları yapar:
1. Kullanıcı adı ve şifre alır
2. `/auth/login` API'sine POST isteği atar
3. Başarılıysa token'ı `localStorage`'a kaydeder
4. Kullanıcıyı `index.html`'e yönlendirir

### `static/index.html`
Ana yönetim paneli. Şunları yapar:
1. `localStorage`'da token yoksa login sayfasına atar
2. Sayfa açılınca tüm ürünleri API'den çekip tabloya yazar
3. Yeni ürün ekleme, düzenleme, silme işlemlerini yönetir
4. Bootstrap ile modern görünüm

### `.env`
Veritabanı bağlantı bilgileri:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=1
DB_NAME=apiprojedb
```
> Bu dosyayı Git'e yükleme! Gizli bilgiler içerir.

---

## Nasıl Çalışıyor? (Akış)

```
Kullanıcı → login.html → POST /auth/login → token alır
    ↓
index.html → GET /urunler/ → ürünleri listeler
    ↓
Ekle/Düzenle → POST veya PUT /urunler/ → veritabanına yazar
    ↓
Sil → DELETE /urunler/{id} → veritabanından siler
```

---

## Bağımlılıklar (`requirements.txt`)

| Paket | Ne işe yarıyor |
|---|---|
| `fastapi` | Web framework, API endpoint'leri |
| `uvicorn` | ASGI sunucusu, FastAPI'yi çalıştırır |
| `sqlalchemy` | ORM: Python ile veritabanı işlemleri |
| `pymysql` | Python'dan MySQL'e bağlantı sürücüsü |
| `cryptography` | pymysql'in güvenli bağlantı için ihtiyaç duyduğu paket |
| `python-dotenv` | `.env` dosyasını okur |
| `pydantic` | Veri doğrulama ve şema tanımlama |
| `aiofiles` | Statik HTML dosyalarını sunmak için |

---

## Veritabanı

- **Tür:** MySQL
- **Veritabanı adı:** `apiprojedb`
- **Tablo:** `urunler`
- **Yönetim:** phpMyAdmin → `http://SUNUCU_IP/phpmyadmin`

> Tablolar `main.py` ilk çalıştırıldığında otomatik oluşturulur.
