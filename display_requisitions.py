from add_requisition import add_requisition
from requisition_approval import requisition_approval

def display_requisitions(requisition):
    print("\nPrinting requisitions:")
    print("Date:", requisition["date"])
    print("Requisition ID:", requisition["req_id"])
    print("Staff ID:", requisition["staff_id"])
    print("Staff Name:",requisition["staff_name"])
    print("Total $", requisition["total"])
    print("Status:", requisition["status"])
    print("Approval Reference Number:", requisition["approval_ref"])
    
    # Run all tasks
    data = add_requisition() 
    requisition_approval(data)
    display_requisitions(data)