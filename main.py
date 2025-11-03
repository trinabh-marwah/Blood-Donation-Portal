# main.py
from admin import admin_login, admin_menu
from donor import donor_login, donor_menu, register_donor
from recipient import recipient_login, recipient_menu, register_recipient
from utils import init_files
def main_menu():
    init_files()
    while True:
        print("\n=== Blood Donation & Request Portal ===")
        print("1. Admin Login")
        print("2. Donor Login")
        print("3. Register as New Donor")
        print("4. Recipient Login")
        print("5. Register as New Recipient")
        print("6. Exit")
        choice = input("Select an option: ")
        if choice == '1':
            if admin_login(): # Only show menu if login is successful
                admin_menu()
        elif choice == '2':
            donor_id = donor_login()
            if donor_id: # Only show menu if login is successful
                donor_menu(donor_id)
        elif choice == '3':
            register_donor()
        elif choice == '4':
            recipient_id = recipient_login()
            if recipient_id: # Only show menu if login is successful
                recipient_menu(recipient_id)
        elif choice == '5':
            register_recipient()
        elif choice == '6':
            print("Thank you for using the portal. Goodbye!")
            break
        else:
            print("Invalid choice. Please select from 1-6.")
if __name__ == "__main__":
    main_menu()
