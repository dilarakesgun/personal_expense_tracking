from datetime import datetime , timedelta
from utils.data import data_load

def filter_reports(period="week"):
    records = data_load()
    today = datetime.today()

    if period == "week" :
        start_date = today - timedelta(days=today.weekday())
    elif period == "month" :
        start_date = today.replace(day=1)
    elif period == "year":
        start_date = today.replace(month=1,day=1)
   
    else:
        start_date = datetime.min
    
    final_filtered = [x for x in records if datetime.strptime(x['date'] , "%Y-%m-%d") >= start_date]

    return final_filtered

def show(period="week"):

    final_filtered = filter_reports(period)
    

    if not final_filtered:
        print(f"there is no recording for {period.capitalize()}")
        return
    
    total_income = 0.0
    total_expense = 0.0

    print(f"\n*** {period.capitalize()} Report***")
    print(f"{'Date:': <12} {'Type:': <8} {'Category' :<15} {'Amount' :>12} Note")
    print("*"*100)

    for x in final_filtered:
        amount = float(x['amount'])
        print(f"{x['date']:<12} {x['type']:<8} {x['category']:<15} {amount:>10.4f} {x.get('note','')}")
        
        if x['type'] == 'income':
            total_income += amount
        else:
            total_expense += amount
        
   
        
   

        
    print("*"*100)
    print(f"Total income: {total_income: .4f}")
    print(f"Total expense: {total_expense : .4f}")
    print(f"Balance: {total_income - total_expense: .4f}\n " )

