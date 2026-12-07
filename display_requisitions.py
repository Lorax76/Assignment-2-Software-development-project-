# # display_requisitions.py
# Displays requisitions and statistics, and runs the whole program.
# Run this file: python display_requisitions.py

from add_requisition import Requisition, all_requisitions, submit_requisition
from requisition_approval import manager_response


def show_requisitions():
    print("\n--- Requisitions ---")

    for req in all_requisitions:

        print("\nDate:", req.date)
        print("Requisition ID:", req.req_id)
        print("Staff ID:", req.staff_id)
        print("Staff Name:", req.staff_name)
        print("Total: $" + str(req.total))
        print("Status:", req.status)

        if req.approval_ref != "":
            print("Approval Reference Number:", req.approval_ref)
        else:
            print("Approval Reference Number: Not available")

        input("\nPress Enter to view next requisition...")


def show_statistics():
    print("\nDisplaying the Requisition Statistics")

    total = len(all_requisitions)
    approved = 0
    pending = 0
    not_approved = 0

    for req in all_requisitions:

        if req.status == "Approved":
            approved += 1

        elif req.status == "Pending":
            pending += 1

        elif req.status == "Not Approved":
            not_approved += 1

    print("The total number of requisitions submitted:", total)
    print("The total number of approved requisitions:", approved)
    print("The total number of pending requisitions:", pending)
    print("The total number of not approved requisitions:", not_approved)


def run_menu():
    """Menu with two options: submit a requisition or exit."""

    while True:

        if len(all_requisitions) == 0:
            print("\n1. Submit requisition")
        else:
            print("\n1. Add another requisition")

        print("2. Exit")

        choice = input("Choose: ")

        if choice == "1":
            submit_requisition()

        elif choice == "2":
            break

        else:
            print("Please choose 1 or 2.")


def main():

    run_menu()

    if len(all_requisitions) == 0:
        print("No requisitions were submitted.")
        return

    print("\n=== Statistics before manager response ===")
    show_statistics()

    manager_response()

    print("\n=== Requisitions after manager response ===")
    show_requisitions()

    print("\n=== Statistics after manager response ===")
    show_statistics()


if __name__ == "__main__":
    main()
