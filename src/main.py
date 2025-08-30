from utils.records import add_new_record , records_list
from utils.reports import show
from utils.data import export_csv


def main_menu():

    while True:
        print("***** PERSONAL EXPENSE TRACKİNG *****")
        print("\n1-Add record\n2-List the records\n3-Export to CSV\n4-Exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            add_new_record()
        elif choice == "2" :
            records_list()
            print(f"Select for week , month or year income/expense (you can enter for continue):")
            t_choice = input();
            if t_choice == "month":
                show("month");
            elif t_choice == "year":
                show("year")
            else:
                show("week")
        elif choice == "3":
            export_csv()
        
        elif choice == "4" :
            print("Have a nice day !")
            break
        else :
            print("İnvalid choice.\n")



if __name__ == "__main__":
    main_menu()

    


