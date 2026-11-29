import uuid
name=input("Enter your name: ")
email=input("Enter your email: ")
issue=input("Enter the issue you are facing: ")
valid_priority=["low","medium","high"]

while True:
    priority=input("Enter the priority of the issue (low, medium, high): ")
    if priority.lower() in valid_priority:
        break
    else:
        print("Invalid priority. Please enter low, medium, or high.")

ticket_id=str(uuid.uuid4())
print("\nTicket Created Successfully!")
print(f"Ticket ID: {ticket_id}")    
print(f"Name: {name}")
print(f"Email: {email}")
print(f"Issue: {issue}")
print(f"Priority: {priority.capitalize()}")
print(f"Status: Open")