"""
Script untuk inisialisasi database Beauty Journal.
Jalankan SEKALI sebelum menjalankan aplikasi pertama kali
(atau setelah menghapus database).

Cara pakai:
  python database/init_db.py
"""

import sys
import os

# Tambahkan root project ke path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from models import db

def init_database():
    app = create_app()
    with app.app_context():
        os.makedirs('database', exist_ok=True)
        db.create_all()
        print("Database berhasil dibuat!")
        print("File: database/beauty_journal.db")
        print("\nTabel yang dibuat:")
        print("  - users")
        print("  - skincare_products")
        print("  - skincare_logs")
        print("  - skin_conditions")

if __name__ == '__main__':
    init_database()
