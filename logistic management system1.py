from datetime import datetime, timedelta
# CUSTOMER MANAGEMENT
class Customer:
    def __init__(self, customer_id, name, phone, address):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.address = address
    def display_details(self):
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Address:", self.address)
customers = {}
def add_customer():
    try:
        customer_id = int(input("Enter Customer ID: "))
        name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")
        address = input("Enter Address: ")

        customers[customer_id] = Customer(customer_id, name, phone, address)
        print("Customer registered successfully!")
    except ValueError:
        print("Please enter a valid Customer ID.")


# PACKAGE MANAGEMENT 

class Package:
    def __init__(self, package_id, weight, source_address, destination_address):
        self.package_id = package_id
        self.weight = weight
        self.source_address = source_address
        self.destination_address = destination_address
    def display_details(self):
        print("Package ID:", self.package_id)
        print("Weight:", self.weight)
        print("Source:", self.source_address)
        print("Destination:", self.destination_address)
packages = {}
def register_package():
    try:
        package_id = int(input("Enter Package ID: "))
        weight = float(input("Enter Package Weight: "))
        source = input("Enter Source Address: ")
        destination = input("Enter Destination Address: ")
        packages[package_id] = Package(
            package_id,
            weight,
            source,
            destination
        )

        print("Package registered successfully!")

    except ValueError:
        print("Enter valid package details.")


# DELIVERY AGENT MANAGEMENT 

class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
class DeliveryAgent(Person):
    def __init__(self, agent_id, name, phone):
        super().__init__(name, phone)
        self.agent_id = agent_id
        self.available = True
    def display_details(self):
        print("Agent ID:", self.agent_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        if self.available:
            print("Status: Available")
        else:
            print("Status: Assigned")
agents = {}
def add_agent():
    try:
        agent_id = int(input("Enter Agent ID: "))
        name = input("Enter Agent Name: ")
        phone = input("Enter Agent Phone: ")

        agents[agent_id] = DeliveryAgent(agent_id, name, phone)
        print("Delivery agent added successfully!")
    except ValueError:
        print("Enter valid Agent ID.")


#  SHIPMENT MANAGEMENT 

class Shipment:
    def __init__(self, shipment_id, package_id):
        self.shipment_id = shipment_id
        self.package_id = package_id
        self.agent_id = None
        self.shipping_charge = 0
        self.creation_date = datetime.now()
        self.expected_date = None
        self.status = "Registered"
        self.history = []
        self.history.append(f"{self.creation_date} - Registered")
    def display_details(self):
        print("\nShipment ID:", self.shipment_id)
        print("Package ID:", self.package_id)
        print("Agent ID:", self.agent_id)
        print("Shipping Charge:", self.shipping_charge)
        print("Creation Date:", self.creation_date)
        print("Expected Delivery:", self.expected_date)
        print("Status:", self.status)
shipments = {}


#  SHIPPING CHARGE 
def calculate_charge(weight):
    if weight <= 2:
        return 100
    elif weight <= 5:
        return 200
    elif weight <= 10:
        return 300
    else:
        return 500


#  CREATE SHIPMENT 

def create_shipment():
    try:
        shipment_id = int(input("Enter Shipment ID: "))
        package_id = int(input("Enter Package ID: "))
        if package_id not in packages:
            print("Package not found!")
            return
        package = packages[package_id]
        shipment = Shipment(shipment_id, package_id)
        shipment.shipping_charge = calculate_charge(package.weight)
        shipment.expected_date = (datetime.now() + timedelta(days=3)).date()
        shipments[shipment_id] = shipment
        print("Shipment created successfully!")
        print("Shipping Charge:", shipment.shipping_charge)
        print("Expected Delivery:", shipment.expected_date)
    except ValueError:
        print("Enter valid details.")


#  AGENT ASSIGNMENT

def assign_agent():
    try:
        shipment_id = int(input("Enter Shipment ID: "))
        if shipment_id not in shipments:
            print("Shipment not found!")
            return
        available_agent = None
        for agent in agents.values():
            if agent.available:
                available_agent = agent
                break
        if available_agent is None:
            print("No agents available!")
            return
        shipment = shipments[shipment_id]
        shipment.agent_id = available_agent.agent_id
        available_agent.available = False
        shipment.status = "Dispatched"
        shipment.history.append(f"{datetime.now()} - Agent Assigned")
        print("Agent assigned successfully!")
        print("Agent ID:", available_agent.agent_id)
    except ValueError:
        print("Enter valid Shipment ID.")


#  STATUS UPDATE 

def update_status():
    try:
        shipment_id = int(input("Enter Shipment ID: "))
        if shipment_id not in shipments:
            print("Shipment not found!")
            return
        print("\n1. In Transit")
        print("2. Out for Delivery")
        print("3. Delivered")
        print("4. Delayed")
        choice = int(input("Enter status choice: "))
        status_list = {
            1: "In Transit",
            2: "Out for Delivery",
            3: "Delivered",
            4: "Delayed"
        }
        if choice not in status_list:
            print("Invalid choice!")
            return
        shipment = shipments[shipment_id]
        shipment.status = status_list[choice]
        shipment.history.append( f"{datetime.now()} - {shipment.status}")
        print("Status updated successfully!")
    except ValueError:
        print("Enter valid details.")


#  TRACK SHIPMENT

def track_shipment():
    try:
        shipment_id = int(input("Enter Shipment ID: "))
        if shipment_id not in shipments:
            print("Shipment not found!")
            return
        shipment = shipments[shipment_id]
        print("\n----- SHIPMENT TRACKING -----")
        shipment.display_details()
        print("\nDelivery History:")
        for record in shipment.history:
            print(record)
    except ValueError:
        print("Enter valid Shipment ID.")


#FILE HANDLING 

def save_data():
    try:
        with open("delivery_history.txt", "w") as file:
            for shipment in shipments.values():
                file.write(f"Shipment ID: {shipment.shipment_id}\n")
                file.write(f"Package ID: {shipment.package_id}\n")
                file.write(f"Status: {shipment.status}\n")
                file.write(f"Shipping Charge: {shipment.shipping_charge}\n")
        print("Data saved successfully!")
    except Exception as e:
        print("Error while saving data:", e)


# MAIN MENU 
while True:
    print(" LOGISTICS MANAGEMENT SYSTEM")
    print("1. Customer Management")
    print("2. Package Registration")
    print("3. Shipment Creation")
    print("4. Delivery Agent Management")
    print("5. Agent Assignment")
    print("6. Update Delivery Status")
    print("7. Shipment Tracking")
    print("8. Save Data")
    print("9. Exit")
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_customer()
        elif choice == 2:
            register_package()
        elif choice == 3:
            create_shipment()
        elif choice == 4:
            add_agent()
        elif choice == 5:
            assign_agent()
        elif choice == 6:
            update_status()
        elif choice == 7:
            track_shipment()
        elif choice == 8:
            save_data()
        elif choice == 9:
            print("Thank you!")
            break
        else:
            print("Invalid choice!")
    except ValueError:
        print("Please enter a number.")
