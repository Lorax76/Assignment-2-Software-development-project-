# add_requisition.py
# Purchase Requisition System (Assessment 2)
# Holds the shared data, the Requisition class and the submit function.

req_counter = 10000      # global counter for unique requisition IDs
all_requisitions = []    # stores every requisition object

AUTO_APPROVE_LIMIT = 500  # totals below this are approved automatically


class Requisition:
    def __init__(self, date, staff_id, staff_name):
        global req_counter
        req_counter = req_counter + 1

        self.req_id = req_counter
        self.date = date
        self.staff_id = staff_id
        self.staff_name = staff_name
        self.total = 0
        self.status = "Pending"
        self.approval_ref = ""

        all_requisitions.append(self)

    def _generate_approval_ref(self):
        return self.staff_id + str(self.req_id)[-3:]

    def add_requisition(self, items):
        """items is a list of (item_name, price). Returns the total."""
        total = 0
        for name, price in items:
            total = total + price

        if total == int(total):
            total = int(total)

        self.total = total
        return total

    def approve_requisition(self):
        """Approve automatically if under the limit, otherwise Pending."""
        if self.total < AUTO_APPROVE_LIMIT:
            self.status = "Approved"
            self.approval_ref = self._generate_approval_ref()
        else:
            self.status = "Pending"

    def respond_to_requisition(self, decision):
        """Manager decision ('yes' or 'no') for a pending requisition."""
        if self.status != "Pending":
            print("This requisition is not pending.")
        elif decision == "yes":
            self.status = "Approved"
            self.approval_ref = self._generate_approval_ref()
        elif decision == "no":
            self.status = "Not approved"
        else:
            print("No valid decision. Status stays Pending.")

    def display_requisition(self):
        print("\nDate:", self.date)
        print("Requisition ID:", self.req_id)
        print("Staff ID:", self.staff_id)
        print("Staff Name:", self.staff_name)
        print("Total: $" + str(self.total))
        print("Status:", self.status)

        if self.approval_ref != "":
            print("Approval Reference Number:", self.approval_ref)
        else:
            print("Approval Reference Number: Not available")

    @staticmethod
    def display_requisitions():
        for req in all_requisitions:
            req.display_requisition()

    @staticmethod
    def requisition_statistics():
        approved = 0
        pending = 0
        not_approved = 0

        for req in all_requisitions:
            if req.status == "Approved":
                approved = approved + 1
            elif req.status == "Pending":
                pending = pending + 1
            elif req.status == "Not approved":
                not_approved = not_approved + 1

        print("\nDisplaying the Requisition Statistics")
        print("The total number of requisitions submitted:", len(all_requisitions))
        print("The total number of approved requisitions:", approved)
        print("The total number of pending requisitions:", pending)
        print("The total number of not approved requisitions:", not_approved)

        return len(all_requisitions), approved, pending, not_approved


def get_price():
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input("Item Price: "))
        except ValueError:
            print("Please enter a number.")


def submit_requisition():
    date = input("Date (dd/mm/yyyy): ")
    staff_id = input("Staff ID: ")
    staff_name = input("Staff Name: ")

    req = Requisition(date, staff_id, staff_name)
    print("Requisition ID:", req.req_id)

    items =  []
    while True:
        item_name = input("Item Name: ")
        item_price = get_price()
        items.append((item_name, item_price))

        another = input("Add another item (Yes/No)? ").lower().strip()
        if another != "yes":
            break

    print("Total: $" + str(req.add_requisition(items)))

    req.approve_requisition()
    print("Status:", req.status)