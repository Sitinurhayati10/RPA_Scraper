"""
Script untuk scraping LinkedIn tanpa input file eksternal.
Menggunakan daftar perusahaan acak sebagai input dan menyimpan hasil ke CSV.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scraper.linkedin_scraper import LinkedInCompanyScraper
import random

# Daftar perusahaan acak untuk di-scrap (>400 perusahaan)
RANDOM_COMPANIES = [
    # Perbankan & Keuangan
    "PT Bank Central Asia", "PT Bank Mandiri", "PT Bank Rakyat Indonesia", 
    "PT Bank Negara Indonesia", "PT Bank Tabungan Negara", "PT Bank Danamon Indonesia",
    "PT Bank CIMB Niaga", "PT Bank UOB Indonesia", "PT Bank OCBC NISP", 
    "PT Bank Maybank Indonesia", "PT Bank Permata", "PT Bank Bukopin", 
    "PT Bank Mega", "PT Bank Sinarmas", "PT Bank Maspion", "PT Bank Mayapada",
    "PT Bank Jatim", "PT Bank Jabar Banten", "PT Bank DKI", "PT Bank Jateng",
    "PT Bank Sumut", "PT Bank Nagari", "PT Bank Sulselbar", "PT Bank Papua",
    
    # Telekomunikasi & IT
    "PT Telekomunikasi Indonesia", "PT XL Axiata", "PT Indosat Ooredoo Hutchison",
    "PT Smartfren Telecom", "PT Tri Indonesia", "PT Solusi Tunas Pratama",
    "PT Tower Bersama", "PT Link Net", "PT Moratelindo", "PT Centrin Online",
    "PT Bukalapak", "PT Tokopedia", "PT GoTo Gojek Tokopedia", "PT Traveloka Indonesia",
    "PT Shopee Indonesia", "PT Blibli.com", "PT Bhinneka Mentari", "PT Kredivo",
    "PT Flip", "PT OVO", "PT Dana", "PT LinkAja", "PT Midtrans", "PT Xendit",
    "PT Ruangguru", "PT Zenius Education", "PT Cermati", "PT Pinhome", "PT 99.co",
    "PT Tiket.com", "PT Pegi Pegi", "PT Matahari Putra Prima", "PT Trans Digital",
    "PT Indocyber Global Teknologi", "PT Amartha", "PT Modalku", "PT KoinWorks",
    "PT Crowdo", "PT Estimize", "PT Alami", "PT UangTeman", "PT Taralite", "PT FinAccel",
    
    # Manufaktur & Industri
    "PT Astra International", "PT Indofood Sukses Makmur", "PT Unilever Indonesia",
    "PT Nestle Indonesia", "PT Samsung Electronics Indonesia", "PT LG Electronics Indonesia",
    "PT Toyota Motor Manufacturing Indonesia", "PT Honda Prospect Motor", "PT Daihatsu Motor",
    "PT Suzuki Indomobil Sales", "PT Mitsubishi Motors Indonesia", "PT Isuzu Astra Motor",
    "PT Ford Indonesia", "PT BMW Group Indonesia", "PT Mercedes-Benz Indonesia",
    "PT Pertamina", "PT Chevron Pacific Indonesia", "PT Total E&P Indonesie",
    "PT Freeport Indonesia", "PT Vale Indonesia", "PT Antam", "PT Newmont Nusa Tenggara",
    "PT Rio Tinto Indonesia", "PT Barrick Indonesia", "PT Gunung Raja Paksi",
    "PT Krakatau Steel", "PT Gudang Garam", "PT Djarum", "PT Bentoel Internasional Investama",
    "PT Mayora Indah", "PT Indo Tambangraya Megah", "PT Barito Pacific", "PT Media Nusantara Citra",
    "PT Lippo Karawaci", "PT Alam Sutera Realty", "PT Sinarmas Land", "PT Agung Podomoro Land",
    "PT Adhi Karya", "PT Waskita Karya", "PT Nusantara Infrastructure", "PT Jasa Marga",
    "PT Semen Indonesia", "PT Holcim Indonesia", "PT Indocement Tunggal Prakarsa", 
    "PT Conch Cement Indonesia", "PT Krama Yudha Tiga Berlian", "PT Astra Honda Motor",
    "PT Yamaha Indonesia Manufacturing", "PT Tjiwi Kimia", "PT Pabrik Kertas Tjiwi Kimia",
    "PT Asia Pacific Rayon", "PT RGE Cellulose Fibre Indonesia", "PT Widodo Makmur Perkasa",
    "PT Charoen Pokphand Indonesia", "PT Austindo Plantation", "PT Salim Ivomas Pratama",
    "PT Sampoerna Agro", "PT SMART Tbk", "PT Mitra Adiperkasa", "PT Matahari Department Store",
    "PT Ramayana Lestari Sentosa", "PT Hero Supermarket", "PT Indomaret", "PT Alfamart",
    "PT Lotte Shopping Indonesia", "PT AEON Mall Indonesia", "PT Summarecon Mall",
    "PT Modernland Realty", "PT PP Presisi", "PT PP London Sumatra", "PT Multi Bintang Indonesia",
    "PT Surya Citra Televisi", "PT MNC Studios", "PT Trans Corp", "PT Elang Mahkota Teknologi",
    "PT Rajawali Corpora", "PT Tempo Scan Pacific", "PT Kalbe Nutritionals", "PT Dexa Medica",
    "PT Kimia Farma", "PT Bio Farma", "PT Siloam Hospitals", "PT Prodia Laboratories",
    
    # Transportasi & Logistik
    "PT Garuda Indonesia", "PT Lion Air", "PT Sriwijaya Air", "PT Batik Air",
    "PT Citilink Indonesia", "PT Wings Abadi Airlines", "PT Pelni", "PT ASDP Indonesia Ferry",
    "PT Kereta Api Indonesia", "PT KAI Commuter", "PT MRT Jakarta", "PT LRT Jakarta",
    "PT TransJakarta", "PT Angkasa Pura I", "PT Angkasa Pura II", "PT Gapura Angkasa",
    "PT Pelabuhan Indonesia I", "PT Pelabuhan Indonesia II", "PT Pelabuhan Indonesia III",
    "PT PTI Toll Road", "PT Jasa Marga", "PT Ciputra Surya", "PT Wijaya Karya",
    "PT Adhi Port", "PT Pelindo Marine Services", "PT PELNI Logistics", "PT Pos Indonesia",
    "PT JNE", "PT J&T Express", "PT TIKI", "PT Wahana Interlogistics", "PT Lion Parcel",
    "PT Ninja Van", "PT Grab Indonesia", "PT Blue Bird", "PT Express Transindo Utama",
    "PT Pindad", "PT Len Industri", "PT ITT", "PT Dirgantara Indonesia", "PT PAL Indonesia",
    "PT ASDP Indonesia Ferry", "PT PELNI", "PT Djakarta Lloyd", "PT Meratus Line",
    "PT Samudera Indonesia", "PT PELNI Maritim", "PT ASDP Indonesia Ferry",
    
    # Energi & Tambang
    "PT PLN", "PT Pertamina", "PT Chevron Pacific Indonesia", "PT Total E&P Indonesie",
    "PT ExxonMobil Cepu", "PT Premier Oil Indonesia", "PT Medco Energi Internasional",
    "PT Elnusa", "PT Geodex", "PT Atlas Resources", "PT Mubadala Petroleum Indonesia",
    "PT Murphy West Java", "PT Star Energy", "PT Thumbs Up Indonesia", "PT Vedanta Zinc International",
    "PT Freeport Indonesia", "PT Vale Indonesia", "PT Antam", "PT Newmont Nusa Tenggara",
    "PT Rio Tinto Indonesia", "PT Barrick Indonesia", "PT Gunung Raja Paksi", "PT Merdeka Copper Gold",
    "PT Aneka Tambang", "PT Timah", "PT Bukit Asam", "PT Adaro Energy", "PT Bumi Resources",
    "PT Indika Energy", "PT Coalindo Investama", "PT Arutmin Indonesia", "PT Kaltim Prima Coal",
    "PT Berau Coal", "PT Astro Energy", "PT Trubaindo Coal Mining", "PT Melakindo Coal Mining",
    
    # Properti & Konstruksi
    "PT Lippo Karawaci", "PT Alam Sutera Realty", "PT Sinarmas Land", "PT Agung Podomoro Land",
    "PT Adhi Karya", "PT Waskita Karya", "PT Nusantara Infrastructure", "PT Jasa Marga",
    "PT Semen Indonesia", "PT Holcim Indonesia", "PT Indocement Tunggal Prakarsa", 
    "PT Conch Cement Indonesia", "PT PP London Sumatra", "PT PP Presisi", "PT Modernland Realty",
    "PT Summarecon", "PT Ciputra Development", "PT Metropolitan Land", "PT Jaya Ancol",
    "PT Pembangunan Jaya Ancol", "PT Pakuwon Jati", "PT Adhi Commuter Properti", 
    "PT TMJ Land", "PT Paramitasari", "PT Central Omega", "PT Bekasi Fajar Industrial Estate",
    "PT Duta Intidaya", "PT Multibintang Tbk", "PT MNC Kapital", "PT Bank Danamon",
    "PT Bank CIMB Niaga", "PT Bank UOB Indonesia", "PT Bank OCBC NISP", 
    "PT Bank Maybank Indonesia", "PT Bank Permata", "PT Bank Bukopin", 
    "PT Bank Mega", "PT Bank Sinarmas", "PT Bank Maspion", "PT Bank Mayapada",
    
    # Retail & Konsumsi
    "PT Matahari Department Store", "PT Ramayana Lestari Sentosa", "PT Hero Supermarket",
    "PT Indomaret", "PT Alfamart", "PT Lotte Shopping Indonesia", "PT AEON Mall Indonesia",
    "PT Summarecon Mall", "PT Sumber Alfaria Trijaya", "PT MAP Aktif Adiperkasa",
    "PT Mitra Adiperkasa", "PT Ace Hardware Indonesia", "PT Informa", "PT Toys Kingdom",
    "PT Gramedia Asri Media", "PT Kino Indonesia", "PT Mayora Indah", "PT Indofood CBP Sukses Makmur",
    "PT Unilever Indonesia", "PT Nestle Indonesia", "PT Frisian Flag Indonesia", "PT Ultra Jaya Milk Industry",
    "PT Coca-Cola Amatil Indonesia", "PT PepsiCo Indonesia", "PT Ajinomoto Indonesia", 
    "PT Monde Mahkota Biskuit", "PT Bentoel Internasional Investama", "PT Gudang Garam",
    "PT Djarum", "PT Nojorono Tobacco International", "PT HM Sampoerna", "PT Philip Morris Indonesia",
    "PT British American Tobacco Indonesia", "PT JT International", "PT Kalbe Nutritionals",
    "PT Dexa Medica", "PT Kimia Farma", "PT Bio Farma", "PT Siloam Hospitals", "PT Prodia Laboratories",
    
    # Media & Hiburan
    "PT Surya Citra Televisi", "PT MNC Studios", "PT Trans Corp", "PT Elang Mahkota Teknologi",
    "PT Rajawali Corpora", "PT Tempo Scan Pacific", "PT Global Mediacom", "PT Visi Media Asia",
    "PT First Media", "PT Biznet Networks", "PT MyRepublic Indonesia", "PT CBM Indonesia",
    "PT Indovision", "PT MNC Vision Networks", "PT Skynindo", "PT Maxstream", "PT Iflix Indonesia",
    "PT Spotify Indonesia", "PT Netflix Indonesia", "PT Disney+ Hotstar Indonesia", "PT Vidio",
    "PT Kapanlagi Youniverse", "PT Liputan6.com", "PT Detik.com", "PT Kompas Gramedia",
    "PT Republika", "PT Pikiran Rakyat", "PT Jawa Pos", "PT Koran Tempo", "PT Investor Daily",
    
    # Tambahan Perusahaan Lainnya
    "PT Telkomsigma", "PT Solusi Tunas Pratama", "PT Multipolar", "PT Infinys System Indonesia",
    "PT Dewaweb", "PT Biznet Gio Nusantara", "PT Matrix Global Network", "PT Arlen Technology",
    "PT Cyberplus", "PT Datakom", "PT Sigma Cipta Caraka", "PT Global Prima Utama",
    "PT Daxa Networks", "PT Andalas Media Informatika", "PT Jasnita", "PT Pasifik Satelit Nusantara",
    "PT Orbit Indonesia", "PT FirstMedia", "PT MNC Sky Vision", "PT Transvision",
    "PT Big TV", "PT OKE Indonesia", "PT Nexmedia", "PT Viva Media", "PT Indovision",
    "PT Smartfren", "PT Hutchison 3 Indonesia", "PT Axis Telekom Indonesia", "PT Flexi",
    "PT Bolt Super 4G", "PT Net 1", "PT Cerewi", "PT Fren Baykar", "PT Mora Telemarketing",
    "PT Bakrie Telecom", "PT Pasifik Satelit Nusantara", "PT Satelindo", "PT Indosat",
    "PT TelkomFlexi", "PT Esia", "PT StarOne", "PT XL", "PT Telkomsel", "PT Indosat Ooredoo",
    "PT Three Indonesia", "PT Smartfren Telecom", "PT Link Net", "PT Moratelindo",
    "PT Centrin Online", "PT Bitniaga", "PT Cibinong Fiber", "PT Palapa Ring",
    "PT Palapa Indah", "PT First Media", "PT Biznet Networks", "PT MyRepublic Indonesia",
    "PT CBM Indonesia", "PT Indovision", "PT MNC Vision Networks", "PT Skynindo",
    "PT Maxstream", "PT Iflix Indonesia", "PT Spotify Indonesia", "PT Netflix Indonesia",
    "PT Disney+ Hotstar Indonesia", "PT Vidio", "PT Kapanlagi Youniverse", "PT Liputan6.com",
    "PT Detik.com", "PT Kompas Gramedia", "PT Republika", "PT Pikiran Rakyat", "PT Jawa Pos",
    "PT Koran Tempo", "PT Investor Daily", "PT Bisnis Indonesia", "PT Media Indonesia",
    "PT Suara Pembaruan", "PT Harian Umum", "PT Radar Bali", "PT Tribun Network",
    "PT Pos Kota", "PT Harian Seputar Indonesia", "PT Harian Kompas", "PT Sinar Harapan",
    "PT Media Group", "PT BeritaSatu Media", "PT Okezone", "PT Liputan6.com", "PT Grid.ID",
    "PT Bola.com", "PT Dream.co.id", "PT Merdeka.com", "PT Fimela.com", "PT Techbiz.id",
    "PT Otomania.com", "PT Nakita.id", "PT Intisari-online.com", "PT Female Daily Network",
    "PT Hijabenka", "PT Zilingo Indonesia", "PT Sale Stock", "PT Urbanindo", "PT Sociolla",
    "PT Ralali", "PT JD.id", "PT Elevenia Indonesia", "PT Lazada Indonesia", "PT Amazon Indonesia",
    "PT Ebay Indonesia", "PT OLX Indonesia", "PT Quikr Indonesia", "PT Mudah.my Indonesia",
    "PT Lamudi Indonesia", "PT Rumah123.com", "PT 99.co", "PT Pinhome", "PT Hipwee", "PT Qerja",
    "PT JobStreet Indonesia", "PT Glints Indonesia", "PT Kalibrr Indonesia", "PT TopKarir",
    "PT Rekrut.id", "PT Karirpad", "PT Urbanhire", "PT HiringRoom", "PT Talentics Indonesia",
    "PT Workwell Indonesia", "PT JobKartel", "PT JobsDB Indonesia", "PT Michael Page Indonesia",
    "PT Robert Walters Indonesia", "PT Hays Indonesia", "PT Randstad Indonesia", "PT Manpower Indonesia",
    "PT Adecco Indonesia", "PT Kelly Services Indonesia", "PT Towers Watson Indonesia", "PT Mercer Indonesia",
    "PT Aon Indonesia", "PT Willis Indonesia", "PT Marsh Indonesia", "PT Lockton Indonesia",
    "PT Chubb Indonesia", "PT Allianz Indonesia", "PT AXA Indonesia", "PT Prudential Indonesia",
    "PT Manulife Indonesia", "PT AIA Indonesia", "PT Aviva Indonesia", "PT BNP Paribas Cardif Indonesia",
    "PT Generali Indonesia", "PT Zurich Indonesia", "PT Munich Re Indonesia", "PT Swiss Re Indonesia",
    "PT MSIG Indonesia", "PT Sompo Indonesia", "PT Tokio Marine Indonesia", "PT Asuransi Jiwa Sinarmas",
    "PT Asuransi BCA Life", "PT Asuransi Tugu Pratama", "PT Asuransi Harta Aman Pratama",
    "PT Asuransi Dayin Mitra", "PT Asuransi Reliance Indonesia", "PT Asuransi Ramayana",
    "PT Asuransi Sinar Mas", "PT Asuransi Panin Dubai Syariah", "PT Asuransi Bumiputera Muda",
    "PT Asuransi Jasa Indonesia", "PT Asuransi Garuda Indonesia", "PT Asuransi Kresna",
    "PT Asuransi Maipark", "PT Asuransi Mubarek", "PT Asuransi Nusantara", "PT Asuransi Patria",
    "PT Asuransi Penta", "PT Asuransi Pratama", "PT Asuransi Raksa", "PT Asuransi Sahabat",
    "PT Asuransi Sequis", "PT Asuransi Setia", "PT Asuransi Tata", "PT Asuransi Umum Bumiputera",
    "PT Asuransi Wana Artha", "PT Asuransi Xinghua", "PT Asuransi Yasmin", "PT Asuransi YKP",
    "PT Asuransi Zebra", "PT Asuransi Zenith", "PT Asuransi Zurich", "PT Asuransi AXA",
    "PT Asuransi Avrist", "PT Asuransi Bina Arta", "PT Asuransi Central Asia", "PT Asuransi Cigna",
    "PT Asuransi Ekspor Indonesia", "PT Asuransi Inhealth", "PT Asuransi Jiwa Al-Amin",
    "PT Asuransi Jiwa Bersama", "PT Asuransi Jiwa Dana Prestasi", "PT Asuransi Jiwa Dhana Pertiwi",
    "PT Asuransi Jiwa Dharma Bakti", "PT Asuransi Jiwa Jasa Mitra", "PT Asuransi Jiwa Manunggal",
    "PT Asuransi Jiwa Multi Arta Sentosa", "PT Asuransi Jiwa Nusantara", "PT Asuransi Jiwa Pancasakti",
    "PT Asuransi Jiwa Patria Dana", "PT Asuransi Jiwa Perdana", "PT Asuransi Jiwa Sejahtera",
    "PT Asuransi Jiwa Sinar Mas", "PT Asuransi Jiwa Syariah", "PT Asuransi Jiwa Tata",
    "PT Asuransi Jiwa Tunas Baru", "PT Asuransi Jiwa Tunas Sejahtera", "PT Asuransi Jiwa Tunas Sinar",
    "PT Asuransi Jiwa Vita", "PT Asuransi Jiwa Wana Artha", "PT Asuransi Jiwa Xing Hua",
    "PT Asuransi Jiwa Yasmin", "PT Asuransi Jiwa YKP", "PT Asuransi Jiwa Zebra",
    "PT Asuransi Jiwa Zenith", "PT Asuransi Jiwa Zurich"
]

def main():
    # Buat direktori output jika belum ada
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Direktori '{output_dir}' telah dibuat.")
    
    # Pilih beberapa perusahaan secara acak (misalnya 10 perusahaan)
    selected_companies = random.sample(RANDOM_COMPANIES, min(10, len(RANDOM_COMPANIES)))
    
    print("Perusahaan yang akan di-scrap:")
    for i, company in enumerate(selected_companies, 1):
        print(f"{i}. {company}")
    
    # Inisialisasi scraper
    scraper = LinkedInCompanyScraper()
    
    try:
        # Proses daftar perusahaan
        scraper.process_company_list(selected_companies)
        
        # Simpan hasil ke CSV
        output_file = os.path.join(output_dir, "linkedin_scraping_results.csv")
        scraper.save_to_csv(output_file)
        
        print(f"\nHasil scraping telah disimpan ke: {output_file}")
        
    except KeyboardInterrupt:
        print("\nProses scraping dihentikan oleh pengguna.")
    except Exception as e:
        print(f"\nTerjadi kesalahan selama proses scraping: {e}")
    finally:
        # Tutup semua resource
        scraper.close()

if __name__ == "__main__":
    main()