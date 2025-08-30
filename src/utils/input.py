from datetime import datetime

def date_input(user_input= "Date (YYY-MM-DD , free=today): "):
    s = input(user_input).strip()

    if not s:
        return datetime.today().strptime("%Y-%m-%d")
    try:
        datetime.strptime(s , "%Y-%m-%d") #girilen tarih doğru formatta mı , kontrol eder
        return s
    except ValueError :
        print("Wrong date format! Exmp: 2025-01-15")
        return date_input(user_input)
    #.strip() başdaki ve sondaki boşlukları temizler

def input_type():
     s = input("Type (income/expense):").strip().lower()
     if s not in {"income" , "expense"} :
         print("Write income or expense")
         return input_type()
     return s

def amount():
     s = float(input("Amount: "))

     try:
         money = float(s)
         if money <= 0 :
             raise ValueError("amount must be bigger than 0 ")
         
         return round (money , 4)
     except Exception :
         print("Invalid amount. Please enter positive number.")
         return amount()