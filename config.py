# config.py

# Konfigurasi Selenium
HEADLESS = False  # Ubah ke True jika ingin menjalankan browser secara tersembunyi
CHROME_OPTIONS = [
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-blink-features=AutomationControlled",
    "--start-maximized"
]

# Konfigurasi Scraping
MIN_DELAY = 5   # detik - waktu tunggu minimum antar permintaan
MAX_DELAY = 15  # detik - waktu tunggu maksimum antar permintaan
GOOGLE_SEARCH_RESULTS = 5
LINKEDIN_TIMEOUT = 30 # detik - waktu tunggu maksimum untuk memuat halaman LinkedIn

# Konfigurasi Enrichment
WEBSITE_TIMEOUT = 10 # detik - waktu tunggu maksimum untuk memuat website

# Konfigurasi SERPApi
SERPAPI_API_KEY = "9484b006167ef163283b08a0b58016d3f4d6537ef3bb1653209b94f39818a0d7" 

# Konfigurasi Proksi 
# Isi dengan daftar proksi residential Anda. Format: "http://user:pass@ip:port"
PROXY_LIST = [
    "http://user1:pass1@proxy1.com:8080",
    "http://user2:pass2@proxy2.com:8080",
]