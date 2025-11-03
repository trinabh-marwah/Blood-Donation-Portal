# recipient.py
from utils import load_data, save_data, RECIPIENTS_FILE, REQUESTS_FILE
from tabulate import tabulate
import datetime
def register_recipient():
    recipients = load_data(RECIPIENTS_FILE)
    name = input("Name: ")
    age = int(input("Age: "))
    blood_group_needed = input("Blood Group Needed: ").upper()
    contact = input("Contact: ")
    recipient_id = f"R{1000 + len(recipients) + 1}"    
    recipient = {
        "recipient_id": recipient_id,
        "name": name,
        "age": age,
        "contact": contact,
        "blood_group_requested": blood_group_needed,
        "registered_on": str(datetime.date.today())
    }    
    recipients.append(recipient)
    save_data(RECIPIENTS_FILE, recipients)
    print(f"Registration successful! Your Recipient ID is {recipient_id}")
    print("Please save this ID for logging in.")
def recipient_login():
    recipient_id = input("Enter your Recipient ID: ").upper()
    recipients = load_data(RECIPIENTS_FILE)
    for r in recipients:
        if r['recipient_id'] == recipient_id:
            print(f"Welcome, {r['name']}!")
            return recipient_id # Return the ID            
    print("Invalid Recipient ID.")
    return None
def recipient_menu(recipient_id):
    while True:
        print("\n=== Recipient Menu ===")
        print("1. Request Blood")
        print("2. Check Request Status")
        print("3. Logout")        
        choice = input("Select an option: ")        
        if choice == '1':
            request_blood(recipient_id)
        elif choice == '2':
            check_request_status(recipient_id)
        elif choice == '3':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")
def request_blood(recipient_id):
    requests = load_data(REQUESTS_FILE)
    recipients = load_data(RECIPIENTS_FILE)
    default_group = ""
    for r in recipients:
        if r['recipient_id'] == recipient_id:
            default_group = r['blood_group_requested']
            break
    group = input(f"Blood Group Needed ({default_group}): ").strip().upper() or default_group
    urgency = input("Urgency (Low/Medium/High): ").capitalize()
    request_id = f"REQ{1000 + len(requests) + 1}"    
    new_request = {
        "request_id": request_id,
        "recipient_id": recipient_id,
        "blood_group": group,
        "urgency": urgency,
        "status": "Pending", # Default status
        "request_date": str(datetime.date.today())
    }    
    requests.append(new_request)
    save_data(REQUESTS_FILE, requests)
    print(f"Request submitted. Your request ID is {request_id}.")
def check_request_status(recipient_id):
    requests = load_data(REQUESTS_FILE)    
    my_requests = [r for r in requests if r['recipient_id'] == recipient_id]    
    if not my_requests:
        print("You have not made any requests.")
        return        
    print("\n--- Your Request History ---")
    table = [[r['request_id'], r['request_date'], r['blood_group'], r['urgency'], r['status']] 
             for r in my_requests]
    print(tabulate(table, headers=["Req ID", "Date", "Blood Group", "Urgency", "Status"]))
