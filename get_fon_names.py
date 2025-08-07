import requests
from bs4 import BeautifulSoup
import pandas as pd


def anglify(word):
    return word.replace('İ', 'I').replace('Ş', 'S').replace('Ğ', 'G').replace('Ü', 'U')\
               .replace('Ö', 'O').replace('Ç', 'C').replace('ı', 'i').replace('ş', 's')\
               .replace('ğ', 'g').replace('ü', 'u').replace('ö', 'o').replace('ç', 'c')


def save_fon_list(fon_names, fon_codes, filename="fon_list.csv", to_excel=False):
    portfolios = [f"{name.split()[0]} PORTFÖY" for name in fon_names]
    df = pd.DataFrame({
        "portfolio_name": portfolios,
        "fon_name": fon_names,
        "fon_code": fon_codes
    })
    if to_excel:
        df.to_excel(filename.replace(".csv", ".xlsx"), index=False)
        print(f"{filename.replace('.csv', '.xlsx')} dosyası kaydedildi.")
    else:
        df.to_csv(filename, index=False)
        print(f"{filename} dosyası kaydedildi.")


def names_scrapper(save_csv=False, save_excel=False):
    first_page_url = "https://www.takasbank.com.tr/tr/kaynaklar/tefas-yatirim-fonlari"
    other_pages_url = "https://www.takasbank.com.tr/tr/kaynaklar/tefas-yatirim-fonlari?page="

    page = requests.get(first_page_url)
    soup = BeautifulSoup(page.content, "html.parser")

    next_page_but = soup.find('a', class_="next")
    number_of_pages = int(next_page_but.find_previous('a', class_=None).text)
    pages_list = [other_pages_url + str(i) for i in range(1, number_of_pages + 1)]

    fon_names = []
    fon_codes = []

    for i in pages_list:
        page = requests.get(i)
        soup = BeautifulSoup(page.content, "html.parser")
        name = soup.findAll('td', class_='text-left')
        code = soup.findAll('td', class_=None)

        for z in name:
            eng_name = anglify(z.text.strip())
            fon_names.append(eng_name)
        for i in code:
            fon_codes.append(i.text.strip())

    portfolio_names = []
    for name in fon_names:
        name_to_be_added = name.split(' ')[0]
        if name_to_be_added not in portfolio_names:
            portfolio_names.append(name_to_be_added)

    # Eğer kayıt istenmişse kaydet
    if save_csv:
        save_fon_list(fon_names, fon_codes, filename="fon_list.csv")
    if save_excel:
        save_fon_list(fon_names, fon_codes, filename="fon_list.csv", to_excel=True)

    return portfolio_names, fon_names, fon_codes
