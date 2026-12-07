from add_requisition import all_requisitions

def manager_response():

    pending = [req for req in all_requisitions if req.status == "Pending"]

    if len(pending) == 0:
        print("\nNo pending requisitions. No manager decision required.")
        return

    print("\nThere are pending requisitions. Manager decision required.")

    for req in pending:

        print("\nDate:", req.date)
        print("Requisition ID:", req.req_id)
        print("Staff ID:", req.staff_id)
        print("Staff Name:", req.staff_name)
        print("Total: $" + str(req.total))
        print("Status:", req.status)

        choice = input(
            "\nApprove (A), Not Approve (N), Leave Pending (P): "
        ).upper()

        if choice == "A":
            req.status = "Approved"
            req.approval_ref = req.staff_id + str(req.req_id)

        elif choice == "N":
            req.status = "Not Approved"

        elif choice == "P":
            pass

        else:
            print("Invalid choice. Status remains Pending.")


if __name__ == "__main__":
    manager_response()