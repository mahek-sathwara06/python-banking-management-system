import datetime
import os

transactions = []

def show_balance(name, masked_acc, balance):
    print("\n🧾 Account Summary")
    print("-" * 30)
    print(f"👤 Account Holder : {name}")
    print(f"🏦 Account Number : {masked_acc}")
    print(f"💰 Balance        : Rs {balance:.2f}")
    print("-" * 00)

def deposit():
    amount = float(input("\n💸 Enter amount to deposit: "))
    if amount < 0:
        print("❌ Invalid amount. Must be positive.")
        return 0
    transactions.append(f"[{datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}] Deposited Rs {amount:.2f}")
    return amount

def withdraw(balance):
    amount = float(input("\n🏧 Enter amount to withdraw: "))
    if amount > balance:
        print("❌ Insufficient funds.")
        return 0
    elif amount < 0:
        print("❌ Amount must be greater than 0.")
        return 0
    transactions.append(f"[{datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}] Withdrawn Rs {amount:.2f}")
    return amount

def mask_account_number(acc_no):
    return '****-****-****-' + acc_no[-4:]

def greet_user(name):
    current_hour = datetime.datetime.now().hour
    if current_hour < 12:
        greeting = "🌞 Good Morning"
    elif 12 <= current_hour < 17:
        greeting = "🌤️ Good Afternoon"
    else:
        greeting = "🌙 Good Evening"
    print(f"\n👋 Hello, {name}! {greeting}!")

def get_valid_account_number():
    while True:
        acc_no = input("\n🔢 Enter your 16-digit account number (digits only): ").strip()
        if acc_no.isdigit() and len(acc_no) == 16:
            return acc_no
        print("❌ Invalid account number. Please enter exactly 16 digits.")

def format_account_number(acc_no):
    return f"{acc_no[:4]}-{acc_no[4:8]}-{acc_no[8:12]}-{acc_no[12:]}"

def load_balance():
    if os.path.exists("last_balance.txt"):
        with open("last_balance.txt", "r") as f:
            return float(f.read())
    return 0

def save_balance(balance):
    with open("last_balance.txt", "w") as f:
        f.write(str(balance))

def main():
    print("=" * 40)
    print("        🏦 BANKING PROGRAM        ")
    print("=" * 40)
    name = input("👤 Enter your name: ")
    password = input("🔐 Set your password: ")  # Simulated login
    print("✅ Login successful!\n")

    greet_user(name)

    acc_no = get_valid_account_number()
    formatted_acc = format_account_number(acc_no)
    masked_acc = mask_account_number(acc_no)
    print(f"✅ Your account number: {formatted_acc}")

    balance = load_balance()
    is_running = True

    while is_running:
        print("\n📋 Main Menu")
        print("-" * 30)
        print("1️⃣  Show Balance")
        print("2️⃣  Deposit")
        print("3️⃣  Withdraw")
        print("4️⃣  Exit")
        print("5️⃣  View Transaction History")
        print("-" * 30)

        choice = input("👉 Enter your choice (1-5): ")

        if choice == "1":
            show_balance(name, masked_acc, balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            save_balance(balance)
            print("\n✅ Balance saved. Thank you for using our service.")
            is_running = False
        elif choice == "5":
            print("\n📒 Transaction History")
            if transactions:
                for t in transactions:
                    print("•", t)
            else:
                print("No transactions yet.")
        else:
            print("❌ That is not a valid choice.")

    print("👋 Goodbye! Have a great day!")

if __name__ == "__main__":
    main()
