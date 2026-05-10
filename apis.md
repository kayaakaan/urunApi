# API Dokümantasyonu

Base URL: `http://SUNUCU_IP:8000`

Swagger (interaktif test arayüzü): `http://SUNUCU_IP:8000/docs`

---

## AUTH — Kimlik Doğrulama

### POST /auth/login
Kullanıcı girişi yapar, başarılıysa token döner.

**İstek gövdesi (JSON):**
```json
{
  "kullanici_adi": "admin",
  "sifre": "admin123"
}
```

**Başarılı cevap (200):**
```json
{
  "token": "apiadmin-token-2024",
  "mesaj": "Giriş başarılı"
}
```

**Hatalı cevap (401):**
```json
{
  "detail": "Kullanıcı adı veya şifre hatalı"
}
```

---

## ÜRÜNLER — CRUD İşlemleri

### GET /urunler/
Tüm ürünleri listeler.

**Cevap (200):**
```json
[
  { "uId": 1, "uAd": "Laptop", "uFiyat": 15000.00, "uStok": 5 },
  { "uId": 2, "uAd": "Mouse",  "uFiyat": 250.00,   "uStok": 20 }
]
```

---

### GET /urunler/{urun_id}
ID'ye göre tek ürün getirir.

**Örnek:** `GET /urunler/1`

**Başarılı cevap (200):**
```json
{ "uId": 1, "uAd": "Laptop", "uFiyat": 15000.00, "uStok": 5 }
```

**Bulunamazsa (404):**
```json
{ "detail": "Ürün bulunamadı" }
```

---

### POST /urunler/
Yeni ürün ekler.

**İstek gövdesi (JSON):**
```json
{
  "uAd": "Klavye",
  "uFiyat": 500.00,
  "uStok": 10
}
```

**Başarılı cevap (201):**
```json
{ "uId": 3, "uAd": "Klavye", "uFiyat": 500.00, "uStok": 10 }
```

---

### PUT /urunler/{urun_id}
Mevcut ürünü günceller. Sadece gönderilenler değişir.

**Örnek:** `PUT /urunler/3`

**İstek gövdesi (JSON) — tüm alanlar opsiyonel:**
```json
{
  "uFiyat": 450.00,
  "uStok": 8
}
```

**Başarılı cevap (200):**
```json
{ "uId": 3, "uAd": "Klavye", "uFiyat": 450.00, "uStok": 8 }
```

---

### DELETE /urunler/{urun_id}
Ürünü siler.

**Örnek:** `DELETE /urunler/3`

**Başarılı cevap:** `204 No Content` (boş gövde)

**Bulunamazsa (404):**
```json
{ "detail": "Ürün bulunamadı" }
```

---

## SAYFALAR

| Sayfa | URL |
|---|---|
| Giriş sayfası | `/static/login.html` |
| Ana panel | `/static/index.html` |
| Swagger UI | `/docs` |
| ReDoc | `/redoc` |

---

## HTTP Durum Kodları

| Kod | Anlamı |
|---|---|
| 200 | Başarılı |
| 201 | Oluşturuldu |
| 204 | Başarılı, içerik yok (silme) |
| 401 | Yetkisiz (yanlış giriş) |
| 404 | Bulunamadı |
| 422 | Geçersiz veri (eksik alan vs.) |
