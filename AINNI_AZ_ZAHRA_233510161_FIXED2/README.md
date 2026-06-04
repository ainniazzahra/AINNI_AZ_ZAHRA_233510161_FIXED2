# Beauty Journal 🌸
Aplikasi web untuk mencatat produk skincare, pemakaian, dan kondisi kulit harian.

---

## Struktur Project

```
beauty_journal/
├── app.py                      # Entry point aplikasi Flask
├── config.py                   # Konfigurasi aplikasi
├── requirements.txt            # Dependency Python
├── README.md
│
├── models/
│   ├── __init__.py             # Inisialisasi db & login_manager
│   ├── user.py                 # Model User
│   ├── skincare_product.py     # Model SkincareProduct
│   ├── skincare_log.py         # Model SkincareLog
│   └── skin_condition.py       # Model SkinCondition
│
├── routes/
│   ├── __init__.py
│   ├── auth.py                 # Register, Login, Logout
│   ├── dashboard.py            # Dashboard
│   ├── products.py             # CRUD Produk Skincare
│   ├── logs.py                 # CRUD Catatan Pemakaian
│   ├── conditions.py           # CRUD Kondisi Kulit
│   └── history.py              # Riwayat Perawatan
│
├── templates/
│   ├── base.html               # Base template (sidebar + topbar)
│   ├── auth_base.html          # Base template halaman auth
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   ├── dashboard/
│   │   └── index.html
│   ├── products/
│   │   ├── index.html
│   │   └── form.html
│   ├── logs/
│   │   ├── index.html
│   │   └── form.html
│   ├── conditions/
│   │   ├── index.html
│   │   └── form.html
│   └── history/
│       └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
└── database/
    └── init_db.py              # Script inisialisasi database
```

---

## Cara Instalasi

### 1. Pastikan Python sudah terinstal
```bash
python --version
# Minimal Python 3.8
```

### 2. Masuk ke folder project
```bash
cd beauty_journal
```

### 3. Buat virtual environment (SANGAT disarankan)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Inisialisasi database (opsional, bisa skip)
Database dibuat otomatis saat `app.py` dijalankan.
Tapi kalau mau manual:
```bash
python database/init_db.py
```

---

## Cara Menjalankan Aplikasi

```bash
python app.py
```

Buka browser, akses: **http://127.0.0.1:5000**

---

## Fitur Aplikasi

| Fitur | Deskripsi |
|-------|-----------|
| Register | Daftar akun baru |
| Login/Logout | Autentikasi dengan username atau email |
| Dashboard | Ringkasan statistik + data terbaru |
| Produk Skincare | CRUD produk skincare |
| Catatan Pemakaian | CRUD log pemakaian harian |
| Kondisi Kulit | CRUD catatan kondisi kulit harian |
| Riwayat | Filter riwayat berdasarkan tanggal |

---

## Keamanan

- Password di-hash menggunakan Werkzeug (PBKDF2)
- Session management dengan Flask-Login
- Setiap user hanya bisa akses data miliknya sendiri
- Login required pada semua halaman kecuali auth

---

## Teknologi

- **Backend**: Python Flask + SQLAlchemy
- **Database**: SQLite
- **Frontend**: HTML + CSS + Bootstrap 5
- **Auth**: Flask-Login + Werkzeug
- **Font**: Playfair Display + Nunito (Google Fonts)
