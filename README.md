# Automation Testing PMB Alazhar Pontianak

## Deskripsi
Project ini adalah automation testing untuk proses pendaftaran online siswa di PMB Alazhar Pontianak. 
Tujuan automation ini adalah untuk memastikan fitur registrasi berjalan sesuai ekspektasi, mulai dari pengisian form, validasi input, hingga mendapatkan username dan password.

## Prerequisites
- Python 3.10+
- Selenium
- WebDriver (ChromeDriver / geckodriver sesuai browser)
- pytest
- Virtual environment (optional tapi disarankan)

## Struktur Folder
- pages/          -> Page Object Model
- tests/          -> Test case automation
- utils/          -> Helper / Utility functions
- requirements.txt -> Library requirements
- README.md       -> Penjelasan project

## Menjalankan Test
1. Clone repository:
   ```bash
   git clone <repo-url>
2. Aktifkan virtual enviroment:
    python -m venv venv
    source venv/bin/activate   # Linux / Mac
    venv\Scripts\activate      # Windows
3. Install dependencies:
    pip install -r requirements.txt
4. Jalankan semua test:
    pytest tests



