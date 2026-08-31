from tabulate import tabulate

class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity
       
    def get_cost(self):

        shoe_list = [] # Read shoe infromation from file into a list.

        with open("inventory.txt", "r") as file:
            for line in file:
                shoe_data = line.strip().split(",") # Getting infromation from inventory.txt file.
                shoe_list.append(shoe_data) # Adding the data to the shoe list.

        user_input_code = input("Enter the shoe code: ") # Getting the code of the shoe the user want to see.  
        user_input_code_upper = user_input_code.upper() # Converting user_input_code to uppercasing if there are any lowercase letters.
        shoe_instance = Shoe("", user_input_code_upper, "", 0, 0) # Instance with dummy values.
        
        for shoe_data in shoe_list:
            if shoe_data[1] == shoe_instance.code:
                return float(shoe_data[3])
        return None

    def get_quantity(self):
            
            shoe_list = []

            with open("inventory.txt", "r") as file:
                for line in file:
                    shoe_data = line.strip().split(",")
                    shoe_list.append(shoe_data)

            user_input_code = input("Enter the shoe code: ").upper()
            shoe_instance = Shoe("", user_input_code, "", 0, 0)

            for shoe_data in shoe_list:
                if shoe_data[1] == shoe_instance.code:
                    return int(shoe_data[4]) 

    def __str__(self):

        return f"country = {self.country}, code = {self.code}, product = {self.product}, cost = {self.cost}, quantity = {self.quantity} \n"

shoe_list = []

def read_shoes_data():
    try:
        with open("inventory.txt", "r") as file:
            next(file)  # Skips the first line (header).
            for line in file:
                shoe_data = line.strip().split(",")
                shoe = Shoe(shoe_data[0], shoe_data[1], shoe_data[2], shoe_data[3], shoe_data[4] )
                shoe_list.append(shoe)

            headers = ["Country", "Code", "Product", "Cost", "Quantity"]

            shoe_data_table = [[shoe.country, shoe.code, shoe.product, shoe.cost, shoe.quantity] for shoe in shoe_list]
            
            print(tabulate(shoe_data_table, headers = headers, tablefmt = "grid"))

    except FileNotFoundError:
        print("inventory.txt not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    return shoe_list


def capture_shoes():

    try:
        country = input("Enter the country: ") # Input for shoe data.
        code = input("Enter the code: ").upper()
        product = input("Enter the product: ")
        cost = float(input("Enter the cost: "))
        quantity = int(input("Enter the quantity: "))

        new_shoe = Shoe(country, code, product, cost, quantity) # Shoe object.

        shoe_list.append(new_shoe) # Appending shoe object to shoe_list.

        print("Shoe data captured successfully.")

    except ValueError:
        print("Invalid input. Please enter a valid number for cost and quantity")
    except Exception as e:
        print(f"An error occurred: {e}")

def view_all(shoe_list):

    headers = ["Country", "Code", "Product", "Cost", "Quantity"]

    shoe_data_table = [[shoe.country, shoe.code, shoe.product, shoe.cost, shoe.quantity] for shoe in shoe_list]
    
    print(tabulate(shoe_data_table, headers = headers, tablefmt = "grid"))

def re_stock():

    low_stock_shoes = []
    
    shoe_list.clear() # Clear the shoe_list.

    with open("inventory.txt", "r") as file:# Read shoe data from the file.
        next(file)  # Skips the first line (header).
        for line in file:
            shoe_data = line.strip().split(",")
            shoe_list.append(Shoe(shoe_data[0], shoe_data[1], shoe_data[2], float(shoe_data[3]), int(shoe_data[4])))

            if int(shoe_data[4]) <= 15:
                low_stock_shoes.append(Shoe(shoe_data[0], shoe_data[1], shoe_data[2], float(shoe_data[3]), int(shoe_data[4])))

    if not low_stock_shoes:
        print("No shoes require restocking.")
        return

    print("Shoes requiring restocking:")
    headers = ["Country", "Code", "Product", "Cost", "Quantity"]
    shoe_data_table = [[shoe.country, shoe.code, shoe.product, shoe.cost, shoe.quantity] for shoe in low_stock_shoes]
    print(tabulate(shoe_data_table, headers=headers, tablefmt="pretty"))

    user_response = input("Do you want to restock any of these shoes? (yes/no): ").lower()

    if user_response == "yes":
        selected_code = input("Enter the code of the shoe you want to restock: ").upper()
        selected_shoe = next((shoe for shoe in low_stock_shoes if shoe.code == selected_code), None)

        if selected_shoe:
            new_quantity = int(input(f"Enter the quantity to restock for {selected_shoe.product}: "))
            selected_shoe.quantity += new_quantity
            
            for shoe in shoe_list: # Update the quantity in the original shoe_list.
                if shoe.code == selected_code:
                    shoe.quantity = selected_shoe.quantity

            with open("inventory.txt", "w") as file: # Updating the file with the new quantities.
                file.write("Country,Code,Product,Cost,Quantity\n")  # Writing back the header line.
                for shoe in shoe_list:
                    file.write(f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n")

            print(f"Restocking completed for {selected_shoe.product}.")
        else:
            print("Invalid code. Restocking not performed.")
    else:
        print("No restocking performed.") 

def search_shoe():

    with open("inventory.txt", "r") as file:
        next(file)  
        for line in file:
            shoe_data = line.strip().split(",")
            shoe_list.append(Shoe(shoe_data[0], shoe_data[1], shoe_data[2], float(shoe_data[3]), int(shoe_data[4])))

    user_response = input("Enter the code of the shoe that you are looking for: ").upper()

    shoe_found = None

    for shoe in shoe_list:
        if user_response == shoe.code:
            shoe_found = shoe

    if shoe_found:
        print(f"Shoe found:\n{shoe_found}")
    else:
        print("Shoe not found in the inventory")


def value_per_item():
    try:
        with open("inventory.txt", "r") as file:
            next(file)  
            for line in file:
                shoe_data = line.strip().split(",")
                cost = float(shoe_data[3])
                quantity = int(shoe_data[4])
                shoe_value = cost * quantity

                print(f"\nShoe: {shoe_data[2]}, Cost: R{cost:.2f}, Quantity: {quantity}, Value: R{shoe_value:.2f}")
    except FileNotFoundError:
        print("File inventory.txt not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
        
def highest_qty():


    try:
        with open("inventory.txt", "r") as file:
            next(file)  # Skip the header line
            shoe_list = [line.strip().split(",") for line in file]

        if not shoe_list or len(shoe_list) < 2:
            print("Not enough data to find the highest quantity.")
            return None

        max_quantity = int(shoe_list[1][4])  
        max_quantity_shoe = shoe_list[1]  

        for shoe_data in shoe_list[2:]:
            quantity = int(shoe_data[4])  
            if quantity > max_quantity:
                max_quantity = quantity
                max_quantity_shoe = shoe_data

        print(f"Max Quantity: {max_quantity}")
        print(f"This shoe is currently on sale: {max_quantity_shoe}")

        return max_quantity

    except FileNotFoundError:
        print("File inventory.txt not found.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None
    
while True:
    print("\n Shoe Inventory Menu:") # Menu
    print("1. Read shoes data from file")
    print("2. Capture new shoes")
    print("3. View all shoes")
    print("4. Re-stock shoes")
    print("5. Search for a shoe") 
    print("6. Calculate value per item") 
    print("7. Find shoe with the highest quantity") 
    print("8. Exit")

    user_choice = int(input("Enter the number of your choice (1-8): "))

    if user_choice == 1:
        read_shoes_data()
    elif user_choice == 2:
        capture_shoes()
    elif user_choice == 3:
        view_all(shoe_list)
    elif user_choice == 4:
        re_stock()
    elif user_choice == 5:
        search_shoe()
    elif user_choice == 6:
        shoe = value_per_item()
    elif user_choice == 7:
        highest_qty()
    elif user_choice == 8:
        print("You are exiting the program. Enjoy your day!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 8.")
