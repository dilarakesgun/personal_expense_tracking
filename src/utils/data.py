import json
import csv
from pathlib import Path

Data = Path(__file__).parent / "data" / "transactions.json"

Export_File = Path(__file__).parent / "data" / "report.csv"


def data_load():
    if not Data.exists():
        return []
    try:
        with open(Data , "r", encoding="utf-8") as f:
            return json.load(f) #json dosyasını python list ya da dicte çevirir
        #open(dosya_yolu , mod , encoding=)  with ... as f => context manager f=>file object
    except json.JSONDecodeError:
        print("Warning : The data file appears to be corrupt , continuing with an empty list ")
        return []

def save_data(records):
    Data.parent.mkdir(parents=True , exist_ok=True)
    #dosyanın bulunduğu klasörün var olup olmadığını kontrol eder ve yoksa oluşturur , parents_True=> üst klasörleri yoksa onları da oluşturur , exist_ok=True=>klasör zaten varsa hata vermeyecek
    with open(Data , "w", encoding="utf-8") as f:
        json.dump(records , f , ensure_ascii=False , indent=2) #ensure_ascii=> türkçe karakterleri düzgün çıkması için
        #json.dump(obj ,file ,) => objecti json formantında dosyaya yazar

def export_csv():
    records = data_load()

    if not records:
        print("There is no registiration yet. CSV couldn't created.")
        return
    
    Export_File.parent.mkdir(parents=True , exist_ok=True)
    with open(Export_File , "w" , newline="" , encoding="utf-8") as f:
        writer = csv.DictWriter(f,fieldnames=["id", "date" , "type","category", "amount" , "note"])
        writer.writeheader()

        for x in records:
            writer.writerow(x)
    
    print(f"CSV report created: {Export_File}")
        