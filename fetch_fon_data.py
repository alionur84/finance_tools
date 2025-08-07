import requests
from datetime import datetime, timedelta
import pandas as pd

def get_fon_history(fonkod, start_date, end_date, save_csv=False, save_excel=False):
    """
    TEFAS API üzerinden fon tarihçesini çeker, isteğe bağlı olarak CSV/Excel'e kaydeder.

    Args:
        fonkod (str): Fon kodu (örn: 'AFT')
        start_date (str): Başlangıç tarihi ('gg.aa.yyyy')
        end_date (str): Bitiş tarihi ('gg.aa.yyyy')
        save_csv (bool): CSV olarak kaydedilsin mi?
        save_excel (bool): Excel olarak kaydedilsin mi?

    Returns:
        pd.DataFrame: Tüm verilerin bulunduğu pandas DataFrame
    """
    url = "https://www.tefas.gov.tr/api/DB/BindHistoryInfo"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}

    def str_to_date(s): return datetime.strptime(s, "%d.%m.%Y")
    def date_to_str(d): return d.strftime("%d.%m.%Y")

    start = str_to_date(start_date)
    end = str_to_date(end_date)
    all_data = []

    chunk_start = start
    while chunk_start <= end:
        chunk_end = min(chunk_start + timedelta(days=89), end)

        payload = {
            "fontip": "YAT",
            "sfontur": "",
            "fonkod": fonkod,
            "fongrup": "",
            "bastarih": date_to_str(chunk_start),
            "bittarih": date_to_str(chunk_end),
            "fonturkod": "",
            "fonunvantip": "",
            "kurucukod": ""
        }

        response = requests.post(url, data=payload, headers=headers)

        if response.ok:
            try:
                json_data = response.json()
                if isinstance(json_data, dict) and "data" in json_data:
                    all_data.extend(json_data["data"])
                else:
                    print(f"Uyarı: 'data' alanı yok veya boş ({chunk_start} - {chunk_end})")
            except Exception as e:
                print(f"JSON ayrıştırma hatası ({chunk_start} - {chunk_end}): {e}")
        else:
            print(f"Hata: {response.status_code} ({chunk_start} - {chunk_end})")

        chunk_start = chunk_end + timedelta(days=1)

    # Eğer veri yoksa boş DataFrame döndür
    if not all_data:
        print("Hiç veri alınamadı.")
        return pd.DataFrame()

    # DataFrame'e dönüştür ve tarih + sütun isimlerini düzenle
    df = pd.DataFrame(all_data)
    df["TARIH"] = pd.to_datetime(df["TARIH"].astype("int64"), unit="ms")

    df = df.rename(columns={
        "TARIH": "tarih",
        "FONKODU": "fon_kodu",
        "FONUNVAN": "fon_adi",
        "FIYAT": "fiyat",
        "TEDPAYSAYISI": "tedavuldeki_pay_sayisi",
        "KISISAYISI": "kisi_sayisi",
        "PORTFOYBUYUKLUK": "portfoy_buyukluk"
    })

    df = df[["tarih", "fon_kodu", "fon_adi", "fiyat", "tedavuldeki_pay_sayisi", "kisi_sayisi", "portfoy_buyukluk"]]

    # Dosya isimleri: fonkod_yyyy-mm-dd.csv/xlsx
    filename_base = f"{fonkod}_{start.strftime('%Y%m%d')}_{end.strftime('%Y%m%d')}"

    if save_csv:
        df.to_csv(f"{filename_base}.csv", index=False)
        print(f"CSV dosyası kaydedildi: {filename_base}.csv")

    if save_excel:
        df.to_excel(f"{filename_base}.xlsx", index=False)
        print(f"Excel dosyası kaydedildi: {filename_base}.xlsx")

    return df
