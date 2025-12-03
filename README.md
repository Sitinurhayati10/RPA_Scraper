# LinkedIn Company Scraper dengan Multi-Step Enrichment

Proyek ini merupakan skrip web scraping otomatis untuk mengumpulkan data perusahaan dari halaman publik LinkedIn dan memperkaya (enrichment) informasi tersebut dengan detail kontak (email dan telepon).

Versi terkini skrip ini telah ditingkatkan untuk meningkatkan akurasi scraping, menambahkan parameter konfigurasi, serta memperbaiki mekanisme penyimpanan data. Berikut adalah deskripsi lengkap mengenai fitur dan penggunaan skrip ini:

## 🎯 Fitur Utama

- **Scraping Halaman Publik LinkedIn:** Mengambil data perusahaan tanpa perlu login.
- **Pencarian Otomatis URL LinkedIn:** Mencari URL perusahaan menggunakan Google Search berdasarkan nama perusahaan dan informasi tambahan.
- **Pengambilan Data Lengkap:**
  - Nama Perusahaan (Company Name)
  - Industri (Industry)
  - Ukuran Perusahaan (Size)
  - Lokasi Kantor Pusat (HQ Location)
  - Website Perusahaan
  - Deskripsi Perusahaan
  - Tautan LinkedIn Perusahaan
- **Multi-Step Enrichment (WAJIB):**
  - **Langkah 1:** Menyisir (crawl) website resmi perusahaan untuk menemukan email, nomor telepon, dan informasi kontak lainnya.
  - **Langkah 2 (Fallback):** Jika tidak ditemukan, melakukan pencarian Google dengan query spesifik (`"nama perusahaan" "email"`, `"nama perusahaan" "contact info"`, dll.).
  - **Langkah 3 (Yellow Pages):** Jika langkah sebelumnya gagal, mencari informasi kontak melalui direktori bisnis seperti Yellow Pages atau Google Business.
- **Output Terstruktur:** Menyimpan semua data yang berhasil dikumpulkan ke dalam file CSV (`linkedin_final.csv`).
- **Penyimpanan Progres:** Secara otomatis menyimpan data sementara setiap 10 perusahaan diproses, dengan kemampuan melanjutkan dari titik terakhir setelah skrip dihentikan.

## ⚠️ Peringatan Penting

Penggunaan skrip ini harus bertanggung jawab dan mematuhi `Terms of Service` dari LinkedIn dan website yang Anda scraping. Web scraping yang berlebihan dapat menyebabkan IP Anda diblokir. Gunakan dengan bijak dan untuk tujuan edukasi atau penelitian yang sah. Struktur HTML dari website dapat berubah sewaktu-waktu, yang dapat menyebabkan skrip berhenti berfungsi.

## 📋 Prasyarat

Sebelum menjalankan skrip ini, pastikan Anda telah menginstal:

1.  **Python 3.7+**
2.  **Google Chrome Browser**
3.  **ChromeDriver:** Skrip ini memerlukan ChromeDriver untuk mengendalikan browser secara otomatis.
    - **Unduh ChromeDriver:** [https://googlechromelabs.github.io/chrome-for-testing/](https://googlechromelabs.github.io/chrome-for-testing/)
    - **Penting:** Pastikan versi ChromeDriver yang Anda unduh **sama dengan versi Google Chrome** yang terinstal di komputer Anda.
    - Letakkan file `chromedriver.exe` (untuk Windows) atau `chromedriver` (untuk macOS/Linux) di folder yang sama dengan skrip Python, atau tambahkan lokasinya ke dalam PATH sistem.

## 🛠️ Cara Instalasi

Ikuti langkah-langkah berikut untuk menyiapkan lingkungan dan menjalankan skrip:

### 1. Clone atau Unduh Kode

Unduh semua file proyek ini ke dalam satu folder.

### 2. Buat Lingkungan Virtual (Direkomendasikan)

Menggunakan lingkungan virtual mencegah konflik antar proyek.

**Untuk macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Untuk Windows:**

```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Instal Dependensi

```bash
pip install -r requirements.txt
```

### 4. Siapkan File Input

Buat file CSV bernama `company_list.csv` dalam folder `Data` dengan format sebagai berikut:

```csv
company_name
Nama Perusahaan 1
Nama Perusahaan 2
...
```

Atau bisa juga menggunakan format:

```csv
Company
Nama Perusahaan 1
Nama Perusahaan 2
...
```

## ▶️ Cara Menjalankan

### Mode Dasar

```bash
python main.py
```

Skrip akan membaca daftar perusahaan dari `Data/company_list.csv` dan menyimpan hasil ke `Data/linkedin_final.csv`.

### Mode dengan Parameter

```bash
python main.py --input "path/to/input.csv" --output "path/to/output.csv" --max 100
```

Parameter:
- `--input`: Path ke file CSV input (default: `Data/company_list.csv`)
- `--output`: Path ke file CSV output (default: `Data/linkedin_final.csv`)
- `--max`: Jumlah maksimum perusahaan yang akan diproses (default: 0 = tidak ada batas)

Contoh:

```bash
python main.py --input "Data/perusahaan_saya.csv" --output "Data/hasil_scraping.csv" --max 50
```

## 📁 Struktur Folder

```
.
├── Data/
│   └── company_list.csv       # File input (harus dibuat sendiri)
├── scraper/
│   ├── __init__.py
│   ├── linkedin_scraper.py    # Inti dari scraper
│   └── contact_enrichment.py  # Modul untuk proses enrichment kontak
├── main.py                    # File utama untuk menjalankan scraper
├── config.py                  # Konfigurasi scraper
├── utils.py                   # Fungsi utilitas umum
├── README.md
```

## ⚙️ Konfigurasi

Anda dapat mengatur beberapa parameter di file `config.py`:

- `HEADLESS`: Atur ke `True` jika ingin menjalankan browser secara tersembunyi
- `MIN_DELAY` & `MAX_DELAY`: Rentang waktu jeda acak antar permintaan (dalam detik)
- `LINKEDIN_TIMEOUT`: Waktu tunggu maksimal saat memuat halaman LinkedIn

## 📤 Format Output

Hasil akan disimpan dalam file CSV dengan kolom-kolom berikut:

1. `name`: Nama resmi perusahaan
2. `industry`: Industri atau sektor bisnis perusahaan
3. `size`: Ukuran perusahaan (jumlah karyawan)
4. `hq_location`: Lokasi kantor pusat perusahaan
5. `website`: Website resmi perusahaan
6. `email`: Email bisnis utama perusahaan
7. `phone`: Nomor telepon utama perusahaan
8. `linkedin_url`: URL lengkap halaman LinkedIn perusahaan
9. `description`: Deskripsi singkat perusahaan dari halaman LinkedIn

## 🧪 Uji Coba

Untuk menguji apakah semuanya berjalan dengan baik:

1. Pastikan Anda memiliki file `Data/company_list.csv` dengan beberapa nama perusahaan
2. Jalankan perintah:

```bash
python main.py --max 5
```

Ini akan memproses maksimal 5 perusahaan untuk pengujian.

## 📝 Catatan Tambahan

- Proses scraping membutuhkan waktu lama karena adanya jeda acak antar permintaan untuk menghindari deteksi dan pemblokiran
- Hasil sementara akan disimpan secara otomatis setiap 10 perusahaan diproses
- Skrip dapat melanjutkan dari titik terakhir setelah dihentikan, meminimalkan duplikasi pekerjaan
- Pastikan koneksi internet stabil dan cepat selama proses berlangsung
- Untuk hasil terbaik, gunakan IP dengan reputasi baik dan koneksi internet yang tidak terputus-putus