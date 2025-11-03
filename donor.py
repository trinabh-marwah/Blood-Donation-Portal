# donor.py
from utils import load_data, save_data, DONORS_FILE
from tabulate import tabulate
import datetime
def register_donor():
    donors = load_data(DONORS_FILE)
    name = input("Name: ")
    age = int(input("Age: "))
    blood = input("Blood Group: ").upper()
    contact = input("Contact: ")
    donor_id = f"D{1000 + len(donors) + 1}"    
    donor = {
        "donor_id": donor_id,
        "name": name,
        "age": age,
        "blood_group": blood,
        "contact": contact,
        "availability": True, # Default to available
        "donation_history": [],
        "registered_on": str(datetime.date.today())
    }    
    donors.append(donor)
    save_data(DONORS_FILE, donors)
    print(f"Registration successful! Your Donor ID is {donor_id}")
    print("Please save this ID for logging in.")
def donor_login():
    donor_id = input("Enter your Donor ID: ").upper()
    donors = load_data(DONORS_FILE)    
    for donor in donors:
        if donor['donor_id'] == donor_id:
            print(f"Welcome, {donor['name']}!")
            return donor_id            
    print("Invalid Donor ID.")
    return None
def donor_menu(donor_id):
    while True:
        print("\n=== Donor Menu ===")
        print("1. Update Availability")
        print("2. View Donation History")
        print("3. Logout")        
        choice = input("Select an option: ")        
        if choice == '1':
            update_availability(donor_id)
        elif choice == '2':
            view_donation_history(donor_id)
        elif choice == '3':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")
def update_availability(donor_id):
    donors = load_data(DONORS_FILE)
    for d in donors:
        if d['donor_id'] == donor_id:
            current_status = "Available" if d['availability'] else "Not Available"
            print(f"Your current status is: {current_status}")
            avail = input("Mark as available to donate? (Y/N): ").strip().upper()
            d['availability'] = True if avail == "Y" else False
            break
    save_data(DONORS_FILE, donors)
    print("Availability updated.")
def view_donation_history(donor_id):
    donors = load_data(DONORS_FILE)    
    for donor in donors:
        if donor['donor_id'] == donor_id:
            history = donor.get('donation_history', []) 
            if not history:
                print("You have no donation history.")
            else:
                print("\n--- Your Donation History ---")
                table = [[item['date'], item['request_id'], item['recipient_id']] 
                         for item in history]
                print(tabulate(table, headers=["Date", "Request ID", "Recipient ID"]))
            return
