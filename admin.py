# admin.py
from utils import load_data, save_data, DONORS_FILE, REQUESTS_FILE
from tabulate import tabulate
import datetime
def admin_login():
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")
    if username == "admin" and password == "admin123":
        print("Admin login successful!")
        return True
    else:
        print("Invalid credentials.")
        return False
def admin_menu():
    while True:
        print("\n=== Admin Menu ===")
        print("1. View Donors")
        print("2. Manage Donors (Add/Update/Delete)")
        print("3. View All Requests")
        print("4. Approve/Decline Requests")
        print("5. Generate Blood Group Report")
        print("6. Logout")
        choice = input("Select an option: ")
        if choice == '1':
            view_donors()
        elif choice == '2':
            manage_donors_menu()
        elif choice == '3':
            view_requests()
        elif choice == '4':
            manage_requests()
        elif choice == '5':
            generate_blood_report()
        elif choice == '6':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")
def view_donors():
    donors = load_data(DONORS_FILE)
    if not donors:
        print("No donors found.")
        return
    table = [[d['donor_id'], d['name'], d['age'], d['blood_group'], 
              "Available" if d['availability'] else "Not Available"] 
             for d in donors]
    print(tabulate(table, headers=["ID", "Name", "Age", "Blood Group", "Availability"]))
def add_donor():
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
    print(f"Donor {name} added successfully with ID {donor_id}.")
def manage_requests():
    requests = load_data(REQUESTS_FILE)
    if not any(r['status'] == 'Pending' for r in requests):
        print("No pending requests found.")
        return
    pending_requests_found = False
    for req in requests:
        if req['status'] == 'Pending':
            pending_requests_found = True
            print(f"\nRequest ID: {req['request_id']}, Recipient ID: {req['recipient_id']}, Blood: {req['blood_group']}, Urgency: {req['urgency']}")
            action = input("Approve (A) / Decline (D) / Skip (S): ").strip().upper()
            if action == "A":
                req['status'] = "Approved"
                print("Request Approved.")
            elif action == "D":
                req['status'] = "Declined"
                print("Request Declined.")
            elif action == "S":
                print("Request Skipped.")
                continue
            else:
                print("Invalid action. Skipping.")
    if not pending_requests_found:
        print("No pending requests to manage.")        
    save_data(REQUESTS_FILE, requests)
def manage_donors_menu():
    while True:
        print("\n--- Manage Donors ---")
        print("1. Add New Donor")
        print("2. Update Donor")
        print("3. Delete Donor")
        print("4. Back to Admin Menu")
        choice = input("Select an option: ")
        if choice == '1':
            add_donor()
        elif choice == '2':
            update_donor()
        elif choice == '3':
            delete_donor()
        elif choice == '4':
            break
        else:
            print("Invalid choice.")
def update_donor():
    donors = load_data(DONORS_FILE)
    donor_id = input("Enter Donor ID to update: ").upper()
    donor_found = False
    for donor in donors:
        if donor['donor_id'] == donor_id:
            donor_found = True
            print(f"Updating data for {donor['name']} (ID: {donor_id})")
            donor['name'] = input(f"Name ({donor['name']}): ") or donor['name']
            try:
                age_input = input(f"Age ({donor['age']}): ")
                donor['age'] = int(age_input) if age_input else donor['age']
            except ValueError:
                print("Invalid age, keeping original.")
            donor['blood_group'] = input(f"Blood Group ({donor['blood_group']}): ").upper() or donor['blood_group']
            donor['contact'] = input(f"Contact ({donor['contact']}): ") or donor['contact']
            print("Donor updated successfully.")
            break            
    if not donor_found:
        print("Donor ID not found.")        
    save_data(DONORS_FILE, donors)
def delete_donor():
    donors = load_data(DONORS_FILE)
    donor_id = input("Enter Donor ID to delete: ").upper()    
    donor_to_delete = None
    for donor in donors:
        if donor['donor_id'] == donor_id:
            donor_to_delete = donor
            break            
    if donor_to_delete:
        confirm = input(f"Are you sure you want to delete {donor_to_delete['name']} (ID: {donor_id})? (Y/N): ").upper()
        if confirm == 'Y':
            donors.remove(donor_to_delete)
            save_data(DONORS_FILE, donors)
            print("Donor deleted successfully.")
        else:
            print("Deletion cancelled.")
    else:
        print("Donor ID not found.")
def view_requests():
    requests = load_data(REQUESTS_FILE)
    if not requests:
        print("No requests found.")
        return        
    table = [[r['request_id'], r['recipient_id'], r['blood_group'], r['urgency'], r['status']] 
             for r in requests]
    print(tabulate(table, headers=["Req ID", "Recip ID", "Blood Group", "Urgency", "Status"]))
def generate_blood_report():
    donors = load_data(DONORS_FILE)
    available_donors = [d for d in donors if d['availability']]    
    if not available_donors:
        print("No available donors for inventory report.")
        return        
    report = {}
    for donor in available_donors:
        bg = donor['blood_group']
        if bg in report:
            report[bg] += 1
        else:
            report[bg] = 1            
    print("\n--- Blood Inventory Report (Available Donors) ---")
    table = list(report.items())
    print(tabulate(table, headers=["Blood Group", "Count"]))
