import pandas as pd
import re
import io

def run_cleaning_pipeline(df):
    """
    Menjalankan pipeline Otomasi No. 1 (Standarisasi Data).
    """
    
    # 1. Bersihkan Nama Kolom
    df.columns = df.columns.str.strip()

    # 2. Bersihkan 'HARGA SATUAN' (Teks -> Angka)
    if 'HARGA SATUAN' in df.columns:
        df['HARGA SATUAN'] = df['HARGA SATUAN'].astype(str).str.replace(',', '.', regex=False)
        df['HARGA SATUAN'] = pd.to_numeric(
            df['HARGA SATUAN'].apply(lambda x: re.sub(r"[^0-9\.]", "", x)), 
            errors='coerce'
        )

    # 3. Standarisasi 'SATUAN'
    if 'SATUAN' in df.columns:
        df['SATUAN_STANDAR'] = df['SATUAN'].str.upper()
        kamus_satuan = {
            'BH': 'BUAH', 'PC': 'PCS', 'PACK': 'PAK', 'MTR': 'METER', 'M': 'METER',
            'LBR': 'LEMBAR', 'BTG': 'BATANG', 'KLG': 'KALENG', 'BOKS': 'BOX',
            'DOS': 'BOX', 'KOTAK': 'BOX'
        }
        df['SATUAN_STANDAR'] = df['SATUAN_STANDAR'].replace(kamus_satuan)

    # 4. Standarisasi Teks Uraian & Spesifikasi
    def bersihkan_teks(teks):
        if not isinstance(teks, str): teks = str(teks)
        teks = teks.lower()
        teks = re.sub(r'[^\w\s]', '', teks) 
        teks = re.sub(r'\d+', '', teks)      
        teks = teks.strip()                 
        teks = re.sub(r'\s+', ' ', teks)     
        return teks

    df['URAIAN_BARANG_STANDAR'] = df['URAIAN BARANG'].apply(bersihkan_teks)
    df['SPESIFIKASI_STANDAR'] = df['SPESIFIKASI'].apply(bersihkan_teks)
    
    return df