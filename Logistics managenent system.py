class customer:
    def __init__(self,customer_id,customer_name,phone_number,email):
        self.customer_id=customer_id
        self.customer_name=customer_name
        self.phone_number=phone_number
        self.email=email
    def display_details(self):
        print(f'customer id is {self.customer_id}')
        print(f'customer name is {self.customer_name}')
        print(f'phone_number is {self.phone_number}')
        print(f'email is {self.email}')
user1=customer(123,'vasanthi',9618445948,"vasanthikalavakuri@gmail.com")
print(user1.customer_id)
print(user1.customer_name)
print(user1.phone_number)
print(user1.email)
user1.display_details()

class package:
    def __init__(self,package_id,weight,source_address,destination_address):
        self.package_id=package_id
        self.weight=weight
        self.source_address=source_address
        self.destination_address=destination_address2
    def display_details(self):
        print(f'package id is {self.package_id}')
        print(f'weight is {self.weight}')
        print(f'source_address is {self.source_address}')
        print(f'destination_address is {self.destination_address}')
user1=package(678,55,'hyderabad','bangalore')
print(user1.package_id)
print(user1.weight)
print(user1.source_address)
print(user1.destination_address)
user1.display_details()

    
    
