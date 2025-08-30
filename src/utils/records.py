import uuid
from utils.data import data_load , save_data
from utils.input import date_input , input_type , amount

def add_new_record():
    print("\n\n**New Record**")

    date = date_input()
    in_out_type = input_type()
    category = input("Category (exmp: grocery ,health , transportation): ").strip() or "general"
    money = float(amount())
    extra_note = input("Note:(if you want)").strip()

    receipt = {
        "id": str(uuid.uuid4()), #beşsiz id için
        "date": date,
        "type": in_out_type,
        "category": category,
        "amount": money,
        "note": extra_note
    }
    records = data_load()
    records.append(receipt)
    save_data(records)

    print("Record appended\n")

def records_list():
    records = data_load()
    total_income = 0.0
    total_expense = 0.0
    
    if not records:
        print("\n there is no registration yet\n")
        return
    print("\n***Records***\n")
    print(f"{'Date:': <12} {'Type:': <6} {'Category' :<15} {'Amount' :>10} Note")
    print("*"*100)
    for x in records:
        amount = float(x["amount"])
        print(f"{x['date'] :<12} {x['type'] :<6} {x['category'] :<15} {amount :>10.4f} {x.get('note' , '')}")
        if x["type"] == "income":
            total_income += amount
        else:
            total_expense += amount


        
    print("*"*100)
    print(f"Total income: {total_income: .4f}")
    print(f"Total expense: {total_expense : .4f}")
    print(f"Balance: {total_income - total_expense: .4f}\n " )
   
