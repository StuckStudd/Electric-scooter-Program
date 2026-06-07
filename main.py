import time
import os
import json
from colorama import Style, Fore

with open("data.json", "r")as f:
    data = json.load(f)
    
def save_data():
    with open("data.json", "w")as f:
        json.dump(data,f, indent=4)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

print(Fore.GREEN + "Welcome to Electro Sile!" + Style.RESET_ALL)
time.sleep(2.5)
clear_console()

if data['name'] == "":
    print("What is your name?")

    reg_name = input("-->> ")

    data['name'] = reg_name
    save_data()
    clear_console()
    print(f"{data['name']} <<-- Welcome to Electro Sile. ")
    time.sleep(1.99)

    clear_console()

while True:
    clear_console()
    print(Fore.GREEN + f"Balance : {data['balance']}" + Style.RESET_ALL)
    print(f"Subscribe : {data['subscribe']}")
    print("==========================")
    print("[1] Rent an electric scooter")
    print("[2] Top up your balance")
    print("[3] Terminate the lease")
    print("[4] Get subscribe on Electro Sile")

    rent = input("-->> ")

    if rent == "1":
        print(f"[1] Scooter : {data['electroscoter']} : 35 Sek per Hour")

        rent_scooter = input("-->> ")

        if rent_scooter == "1":

            data["balance"] -= 35
            data['rent'] = True
            save_data()
            continue

    elif rent == "2":
        print("How much?")
        add_balance = int(input("-->> "))
        data['balance'] += add_balance
        save_data()
        print(Fore.GREEN + "Success!" + Style.RESET_ALL)
        print(f"Balance : {data['balance']}")
        time.sleep(3)
        continue

    elif rent == "3":
        data['rent'] = False
        save_data()
        print(Fore.GREEN + "Success!" + Style.RESET_ALL)
        clear_console()
        print(f"Rent : {data['rent']}")
        time.sleep(2)
        continue

    elif rent == "4":
        if data['subscribe']:
            print(Fore.YELLOW + "You already have a subscription!" + Style.RESET_ALL)
            time.sleep(2)

        elif data['balance'] >= 15:
            data['balance'] -= 15
            data['subscribe'] = True
            save_data()

            print(Fore.GREEN + "Subscription activated!" + Style.RESET_ALL)
            time.sleep(2)

        else:
            print(Fore.RED + "You don't have enough money." + Style.RESET_ALL)
            time.sleep(2)
        

        