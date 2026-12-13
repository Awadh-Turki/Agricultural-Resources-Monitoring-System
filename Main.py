import json

myfile = "users.json"
def load_users():
    try:
        with open(myfile, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

import logging
logging.basicConfig(level=logging.INFO)

def save_users(users):
    try:
        with open(myfile, "w") as file:
            json.dump(users, file)
        logging.debug("User data saved successfully.")
    except Exception as e:
        logging.error(f"Failed to save user data: {e}")

users = load_users()

import atexit
atexit.register(lambda: save_users(users))

def login_menu():
    while True:
        print("\n--- Login Menu ---")
        print("(1) Login")
        print("(2) Create Account")
        print("(3) Exit")

        choice = input("Select an option: ").strip()
        if choice == "1":  
            username = input("Enter your username: ").strip()
            password = input("Enter your password: ").strip()
            if username in users: 
                if users[username]["password"] == password:  
                    print(f"Welcome back, {username}!")
                    return username  
                else:
                    print("*** Incorrect password. Please try again. ***")  
            else:
                print("*** Username not found. Please try again or create an account. ***")  
        elif choice == "2":  
            username = input("Choose a username: ").strip().lower()
            if username in users:  
                print("*** Username already exists. Please try another one. ***")
            else:
                password = input("Create a password: ").strip()
                location = input("Enter your location: ").strip()
                users[username] = {"password": password, "location": location, "cart": []}
                save_users(users)  
                print(f"*** Account created successfully! Welcome, {username}! ***")
                return username
        elif choice == "3":
            exit()
        else:
            print("Invalid Choice. Please Select a Number Again.")
def manage_items():
    print("\n--- Manage Items ---")
    print("(1) Add Item")
    print("(2) Edit Item")
    print("(3) Delete Item")
    print("(0) Back to Menu")

    while True:
        action = int(input("Select an action: "))
        if action == 0:
            print("Returning to the previous menu...")
            break
        elif action in [1, 2, 3]:
            category_choice = int(input("\nSelect a Category: (1) Vegetables (2) Fruits (3) Plants (4) Tools: "))
            category_dict = {
                1: (vegetables, vegetables_file),
                2: (fruits, fruits_file),
                3: (plants, plants_file),
                4: (others, tools_file)
            }
            if category_choice in category_dict:
                selected_category, file_name = category_dict[category_choice]
                if action == 1:  
                    item_name = input("Enter the item name: ").strip()
                    item_price = float(input("Enter the item price: "))
                    item_benefits = input("Enter the item benefits (comma-separated): ").strip().split(", ")
                    new_id = max(selected_category.keys(), default=0) + 1  
                    selected_category[new_id] = {"name": item_name, "price": item_price, "benefits": item_benefits}
                    save_data(selected_category, file_name)  
                    print(f"Item '{item_name}' added successfully!")
                elif action == 2:  
                    item_id = int(input("Enter the ID of the item to edit: "))
                    if item_id in selected_category:
                        item_name = input(f"Enter new name (current: {selected_category[item_id]['name']}): ").strip() or selected_category[item_id]['name']
                        item_price = input(f"Enter new price (current: {selected_category[item_id]['price']}): ").strip()
                        item_price = float(item_price) if item_price else selected_category[item_id]['price']
                        item_benefits = input(f"Enter new benefits (current: {', '.join(selected_category[item_id]['benefits'])}): ").strip()
                        item_benefits = item_benefits.split(", ") if item_benefits else selected_category[item_id]['benefits']
                        selected_category[item_id] = {"name": item_name, "price": item_price, "benefits": item_benefits}
                        save_data(selected_category, file_name)  
                        print(f"Item ID {item_id} updated successfully!")
                    else:
                        print("Invalid item ID.")
                elif action == 3:  
                    item_id = int(input("Enter the ID of the item to delete: "))
                    if item_id in selected_category:
                        deleted_item = selected_category.pop(item_id)
                        save_data(selected_category, file_name)  
                        print(f"Item '{deleted_item['name']}' deleted successfully!")
                    else:
                        print("Invalid item ID.")
            else:
                print("Invalid category choice. Try again.")
        else:
            print("Invalid action. Try again.")


def load_data(file_name):
    try:
        with open(file_name, "r") as file:
            data = json.load(file)
            
            return {int(k): v for k, v in data.items()}
    except FileNotFoundError:
        return {}  


def save_data(data, file_name):
    try:
        with open(file_name, "w") as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        print(f"Error saving data to {file_name}: {e}")

vegetables_file = "vegetables.json"
fruits_file = "fruits.json"
plants_file = "plants.json"
tools_file = "tools.json"

vegetables = load_data(vegetables_file)
fruits = load_data(fruits_file)
plants = load_data(plants_file)
others = load_data(tools_file)


if not vegetables:
    vegetables = {
    1: {"name": "Cucumber", "price": 5, "benefits": ["Hydrating the body", "Maintaining heart and blood vessel health"]},
    2: {"name": "Tomatoes", "price": 7, "benefits": ["Strengthening bones", "Controlling diabetes"]},
    3: {"name": "Cauliflower", "price": 3, "benefits": ["Detoxification", "Improving digestion"]},
    4: {"name": "Potatoes", "price": 8, "benefits": ["Bone protection", "Promoting heart health"]},
    5: {"name": "Green Peppers", "price": 3, "benefits": ["Bone protection", "Promoting heart health"]},
    6: {"name": "Spinach", "price": 2, "benefits": ["Cancer prevention", "Immune system support"]},
    7: {"name": "Beans", "price": 3, "benefits": ["Strengthening bones", "Maintaining a healthy pregnancy"]},
    }
    save_data(vegetables, vegetables_file)

if not fruits:
    fruits = {
    1: {"name": "Durian", "price": 10, "benefits": ["Rich in nutrients", "Boosts energy"]},
    2: {"name": "Rambutan", "price": 5, "benefits": ["Improves digestion", "Strengthens immunity"]},
    3: {"name": "Mangosteen", "price": 8, "benefits": ["Rich in antioxidants", "Supports heart health"]},
    4: {"name": "Cempedak", "price": 6, "benefits": ["Good source of fiber", "Boosts metabolism"]},
    5: {"name": "Lansat", "price": 7, "benefits": ["Promotes healthy skin", "Rich in vitamins"]},
    6: {"name": "Starfruit", "price": 9, "benefits": ["Boosts immunity", "Rich in vitamin C"]},
    }
    save_data(fruits, fruits_file)

if not plants:
    plants = {
    1: {"name": "Roses", "price": 13.75, "benefits": ["Aesthetic appeal", "Used in perfumes"]},
    2: {"name": "Sunflowers", "price": 20, "benefits": ["Produces edible seeds", "Brightens gardens"]},
    3: {"name": "Orchids", "price": 25, "benefits": ["Symbol of beauty", "Requires minimal maintenance"]},
    4: {"name": "Peace Lilies", "price": 25, "benefits": ["Improves air quality", "Beautiful houseplant"]},
    }
    save_data(plants, plants_file)

if not others:
    others = {
    1: {"name": "Hoe", "price": 26},
    2: {"name": "Sickle", "price": 35},
    3: {"name": "Shovel", "price": 15},
    4: {"name": "Fertilizer", "price": 16},
    5: {"name": "Plant Pot", "sizes": {"Large": 18, "Medium": 15, "Small": 13}},
    6: {"name": "Water Sprayer", "sizes": {"10m": 30, "5m": 20, "1m": 10}},
    }
    save_data(others, tools_file)


cart = []

payment_processed = False  

def display_menu():
    print("""
         _      __  __            _        _   
        | |_ __|  \/  | __ _ _ __| | _____| |_ 
     _  | | '__| |\/| |/ _` | '__| |/ / _ \ __| 
    | |_| | |_ | |  | | (_| | |  |   <  __/ |_ 
     \___/|_(_)|_|  |_|\__,_|_|  |_|\_\___|\__| 
    """)
    print("Welcome To Jr.Market! Please Select a Service:")
    print("(1) Buy      - Purchase Items From The Store.")
    print("(2) Farmer   - Access Farmer-Related Services.")  
    print("(3) Customer Service - Contact Customer Service.")
    print("(4) Exit     - Exit The Application.")
    print("-" * 40)

def print_invoice(current_user):
    cart = users[current_user]["cart"]  
    print("\n--- Invoice ---")
    print(f"Customer Name: {current_user}")
    print(f"Location: {users[current_user]['location']}")  
    print("Payment Method : Cash Only")
    print("-" * 20)
    total = 0
    for item in cart:
        print(f"{item['name']:20} - ${item['price']:5.2f} x {item['quantity']:2} = ${item['price'] * item['quantity']:5.2f}")
        total += item['price'] * item['quantity']
    print("-" * 20)
    print(f"Total: ${total:5.2f}")
    print("----------------")
    print("Thank You For Shopping With us!")
    cart.clear()

def show_cart(cart, current_user):
    """Display the items in the user's cart and ask if the user wants to proceed with payment."""
    if not cart:
        print("Your Cart is Empty. You cannot proceed with payment.")
        return 

    print("\n--- Your Cart ---")
    total = 0
    for item in cart:
        print(f"{item['name']} - ${item['price']:5.2f} x {item['quantity']:2} = ${item['price'] * item['quantity']:5.2f}")
        total += item['price'] * item['quantity']
    print(f"Total: ${total:5.2f}")
    print("-" * 20)

    while True:
        proceed = input("Do you want to proceed with payment? (yes/no): ").strip().lower()
        if proceed == "yes":
            print("Proceeding to payment...")
            print_invoice(current_user)
            break
        elif proceed == "no":
            print("You chose not to proceed with payment.")
            break
        else:
            print("Invalid input. Please type 'yes' or 'no'.")
def farmar():
   def choose_season():
    
        seasons = ["Spring", "Summer", "Autumn", "Winter"]
        print("---Season----")
        for i, season in enumerate(seasons, 1):
            print(f"({i}) {season}")
        while True:
            try:
             season_choice = int(input("Enter The Number Corresponding To The Season: "))
             if 1 <= season_choice <= 4:
                return seasons[season_choice - 1]  
             else:
                print("Invalid Choice. Please Select a Number Between 1 and 4.")
            except ValueError:
                print("Invalid Input. Please Enter a Valid Number.")
   def display_vegetables_info(season):
        vegetables_farmer = {
            1: {"name": "Cucumber", "benefits": "Good for health, Hydrating", "seasons": ["Spring", "Summer"], 
                "planting_method": "Plant cucumber seeds in well-drained soil with ample sunlight.", "harvest_duration": "40-50 days"},
            2: {"name": "Tomatoes", "benefits": "Rich in vitamins", "seasons": ["Spring", "Summer"], 
                "planting_method": "Plant tomatoes in well-drained soil with full sunlight.", "harvest_duration": "60-80 days"},
            3: {"name": "Cauliflower", "benefits": "Supports digestion", "seasons": ["Spring", "Autumn"], 
                "planting_method": "Plant cauliflower in cool, moist soil with partial sunlight.", "harvest_duration": "80-100 days"},
            4: {"name": "Potatoes", "benefits": "Rich in carbohydrates", "seasons": ["Spring", "Autumn"], 
                "planting_method": "Plant potatoes in loose, well-drained soil with full sunlight.", "harvest_duration": "80-100 days"},
            5: {"name": "Green Peppers", "benefits": "Rich in vitamins", "seasons": ["Spring", "Summer"], 
                "planting_method": "Plant peppers in well-drained soil with full sunlight.", "harvest_duration": "60-90 days"},
            6: {"name": "Spinach", "benefits": "Rich in iron", "seasons": ["Spring", "Autumn"], 
                "planting_method": "Plant spinach in cool, moist soil with partial sunlight.", "harvest_duration": "40-50 days"},
            7: {"name": "Beans", "benefits": "High in protein", "seasons": ["Spring", "Summer"], 
                "planting_method": "Plant beans in well-drained soil with full sunlight.", "harvest_duration": "50-70 days"}
        }

        for veg_id, veg_data in vegetables_farmer.items():
            print(f"{veg_id}. {veg_data['name']}")
        while True:
            try:
                veg_choice = int(input("Enter The Number Of The Vegetable You Want To Learn About: "))
                if veg_choice in vegetables_farmer:
                     break
                else:
                    print("Invalid Choice. Please Select a Valid Vegetable Number.")
            except ValueError:
                    print("Invalid Input. Please Enter a Valid Number.")

        selected_vegetable = vegetables_farmer[veg_choice]

        print(f"Item: {selected_vegetable['name']}")
        print(f"Benefits: {selected_vegetable['benefits']}")
        print(f"Seasons: {', '.join(selected_vegetable['seasons'])}")
    
        if season.lower() not in [s.lower() for s in selected_vegetable['seasons']]:
            print(f"Warning: It's not the ideal season for planting {selected_vegetable['name']}.")
            print(f"The best season to plant {selected_vegetable['name']} is: {', '.join(selected_vegetable['seasons'])}.")
    
        still_plant = input(f"Do You Still Want To Plant This Item? (yes/no): ").lower()
        if still_plant == "yes":
            print(f"Planting Method: {selected_vegetable['planting_method']}")
            print(f"Harvest Duration: {selected_vegetable['harvest_duration']}")

        more_info = input("Do You Want To Learn About Another Vegetable? (yes/no): ").lower()
        if more_info == "yes":
            display_vegetables_info(season)
   def display_fruits_info(season):
        fruits_farmer = {
             1: {"name": "Durian", "benefits": "Rich in nutrients", "seasons": ["Summer", "Autumn"], 
                 "planting_method": "Plant durian seeds in well-drained, fertile soil with plenty of sunlight.", "harvest_duration": "4-5 years"},
             2: {"name": "Rambutan", "benefits": "Improves digestion", "seasons": ["Summer", "Autumn"], 
                "planting_method": "Plant rambutan trees in well-drained, fertile soil with full sunlight.", "harvest_duration": "2-3 years"},
            3: {"name": "Mangosteen", "benefits": "Supports heart health", "seasons": ["Summer", "Autumn"], 
                "planting_method": "Plant mangosteen seeds in moist, well-drained soil with partial sunlight.", "harvest_duration": "6-8 years"},
            4: {"name": "Cempedak", "benefits": "Boosts metabolism", "seasons": ["Summer", "Autumn"], 
                "planting_method": "Plant cempedak seeds in well-drained soil with ample sunlight.", "harvest_duration": "3-4 years"},
            5: {"name": "Lansat", "benefits": "Promotes healthy skin", "seasons": ["Summer", "Autumn"], 
                "planting_method": "Plant lansat seeds in fertile, well-drained soil with full sunlight.", "harvest_duration": "4-5 years"},
            6: {"name": "Starfruit", "benefits": "Rich in vitamin C", "seasons": ["Summer", "Autumn"], 
                "planting_method": "Plant starfruit seeds in well-drained, slightly acidic soil with plenty of sunlight.", "harvest_duration": "3-4 years"}
        }

        for fruit_id, fruit_data in fruits_farmer.items():
            print(f"{fruit_id}. {fruit_data['name']}")
        while True:
            try:
                fruit_choice = int(input("Enter The Number Of The Fruit You Want To Learn About: "))
                if fruit_choice in fruits_farmer:
                    break
                else:
                    print("Invalid Choice. Please Select a Valid Fruit Number.")
            except ValueError:
                print("Invalid Input. Please Enter a Valid Number.")

        selected_fruit = fruits_farmer[fruit_choice]

        print(f"Item: {selected_fruit['name']}")
        print(f"Benefits: {selected_fruit['benefits']}")
        print(f"Seasons: {', '.join(selected_fruit['seasons'])}")
    
        if season.lower() not in [s.lower() for s in selected_fruit['seasons']]:
            print(f"Warning: It's not the ideal season for planting {selected_fruit['name']}.")
            print(f"The best season to plant {selected_fruit['name']} is: {', '.join(selected_fruit['seasons'])}.")
    
        still_plant = input(f"Do You Still Want To Plant This Item? (yes/no): ").lower()
        if still_plant == "yes":
            print(f"Planting Method: {selected_fruit['planting_method']}")
            print(f"Harvest Duration: {selected_fruit['harvest_duration']}")
        more_info = input("Do You Want To Learn About Another Fruit? (yes/no): ").lower()
        if more_info == "yes":
            display_fruits_info(season)
   def display_plants_info(season):
        plants_farmer = {
            1: {"name": "Roses", "benefits": ["Aesthetic appeal", "Used in perfumes"], "planting_season": "Spring", 
                "planting_method": "Plant in well-drained soil with ample sunlight.", "harvest_duration": "6-8 weeks"},
            2: {"name": "Sunflowers", "benefits": ["Produces edible seeds", "Brightens gardens"], "planting_season": "Spring to early summer", 
                "planting_method": "Plant in a sunny location with well-drained soil.", "harvest_duration": "80-100 days"},
            3: {"name": "Orchids", "benefits": ["Symbol of beauty", "Requires minimal maintenance"], "planting_season": "Year-round in tropical climates", 
                "planting_method": "Plant in a bark-based mix with indirect sunlight.", "harvest_duration": "2-3 years to bloom"},
            4: {"name": "Peace Lilies", "benefits": ["Improves air quality", "Beautiful houseplant"], "planting_season": "Spring", 
                "planting_method": "Plant in rich, well-drained soil and keep in low-light conditions.", "harvest_duration": "6-12 months for flowers"}
        }

        for plant_id, plant_data in plants_farmer.items():
            print(f"{plant_id}. {plant_data['name']}")
        while True:
            try:
                plant_choice = int(input("Enter The Number Of The Plant You Want To Learn About: "))
                if plant_choice in plants_farmer:
                    break
                else:
                    print("Invalid Choice. Please Select a Valid Plant Number.")
            except ValueError:
                print("Invalid Input. Please Enter a Valid Number.")

        selected_plant = plants_farmer[plant_choice]

        print(f"Item: {selected_plant['name']}")
        print(f"Benefits: {', '.join(selected_plant['benefits'])}")
        print(f"Planting Season: {selected_plant['planting_season']}")
        print(f"Planting Method: {selected_plant['planting_method']}")
        print(f"Harvest Duration: {selected_plant['harvest_duration']}")
        more_info = input("Do You Want To Learn About Another Plant? (yes/no): ").lower()
        if more_info == "yes":
            display_plants_info(season)
   def display_tools_info():
        tools_farmer = {
            1: {"name": "Hoe", "benefit": "Used for breaking up soil and removing weeds", "usage": "Grip the handle firmly and use the blade to till the soil or uproot weeds."},
            2: {"name": "Sickle", "benefit": "Ideal for harvesting crops or cutting grass", "usage": "Hold the handle securely and swing the curved blade to cut crops or grass."},
            3: {"name": "Shovel", "benefit": "Used for digging and moving soil or debris", "usage": "Place the blade on the ground, apply pressure with your foot, and lift the soil or debris."},
            4: {"name": "Fertilizer", "benefit": "Enhances soil fertility and boosts plant growth", "usage": "Spread evenly across the soil or mix with water for application as per package instructions."},
            5: {"name": "Plant Pot", "benefit": "Provides a container for planting and growing plants", "usage": "Fill the pot with soil, plant the seeds or saplings, and water appropriately."},
            6: {"name": "Water Sprayer", "benefit": "Efficiently waters plants and applies liquid fertilizers", "usage": "Fill the sprayer with water or fertilizer solution and spray evenly over the plants."},
        }

        for tool_id, tool_data in tools_farmer.items():
            print(f"{tool_id}. {tool_data['name']}")
        while True:
            try:
                tool_choice = int(input("Enter The Number Of The Tool You Want To Learn About: "))
                if tool_choice in tools_farmer:
                    break
                else:
                    print("Invalid Choice. Please Select a Valid Tool Number.")
            except ValueError:
                print("Invalid Input. Please Enter a Valid Number.")

        selected_tool = tools_farmer[tool_choice]

        print(f"Item: {selected_tool['name']}")
        print(f"Benefit: {selected_tool['benefit']}")
        print(f"Usage: {selected_tool['usage']}")
        more_info = input("Do You Want To Learn About Another Tool? (yes/no): ").lower()
        if more_info == "yes":
            display_tools_info()
   def main():
        season = choose_season()

        while True:
            print("\n---Category---")
            print("(1) Vegetables")
            print("(2) Fruits")
            print("(3) Plants")
            print("(4) Tools")
            print("(5) Exit")

            try:
                category_choice = int(input("Enter Your Choice: "))
                if category_choice == 1:
                    display_vegetables_info(season)
                elif category_choice == 2:
                    display_fruits_info(season)
                elif category_choice == 3:
                    display_plants_info(season)
                elif category_choice == 4:
                    display_tools_info()
                elif category_choice == 5:
                    print("Exiting Program.")
                    break
                else:
                    print("Invalid Choice. Please Select a Valid Category.")
            except ValueError:
                print("Invalid Input. Please Enter a Valid Number.")
   if __name__ == "__main__":
     main()  

def customer_service():
    print("\n--- Customer Service ---")
    print("We are always happy to serve you. Please contact us via the following:")
    print("1. Phone: +60 11-0000 0000")
    print("2. Phone: +60 11-0000 0000")
    print("Email: support@jrmarket.com")
    print("----------------")

def buy_items(item_list, item_type, current_user):
    while True:
        print(f"\n--- {item_type} Menu ---")
        for key, value in item_list.items():
            print(f"{key}. {value['name']}")
        print("0. Back to category menu")

        try:
            choice = int(input("Select an item to buy (or 0 to go back): "))
            if choice == 0:
                break

            if choice in item_list:
                selected_item = item_list[choice]

                print("\n--- Item Details ---")
                print(f"1. Name: {selected_item['name']}")
                if 'price' in selected_item:
                    print(f"2. Price: ${selected_item['price']}")
                if 'benefits' in selected_item:
                    print("3. Benefits:")
                    for benefit in selected_item['benefits']:
                        print(f"   - {benefit}")
                if 'sizes' in selected_item:
                    print("Available Sizes and Prices:")
                    for size, price in selected_item['sizes'].items():
                        print(f"   {size}: ${price}")

                quantity = int(input(f"\nHow many {selected_item['name']} would you like to buy? "))
                if 'price' in selected_item:
                    price = selected_item['price']
                elif 'sizes' in selected_item:
                    size_choice = input("Select a size: ")
                    price = selected_item['sizes'].get(size_choice, None)
                    if price is None:
                        print("Invalid size selected. Try again.")
                        continue
                else:
                    print("Item pricing information is missing.")
                    continue

                users[current_user]["cart"].append({"name": selected_item['name'], "price": price, "quantity": quantity})
                save_users(users)
                print(f"{selected_item['name']} x {quantity} added to cart.")

                continue_choice = input("Would you like to buy another item? (yes/no): ").strip().lower()
                if continue_choice == 'no':
                    break
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main_menu():
    current_user = login_menu() 
    while True:
        display_menu()
        choice = int(input("Select an Option: "))
        if choice == 1:
            while True:
                print("\n--- Categories ---")
                print("(1) Vegetables")
                print("(2) Fruits")
                print("(3) Plants")
                print("(4) Tools")
                print("(5) Go to Cart")
                print("(6) Manage Items")  
                print("(0) Exit")
                category_choice = int(input("Select a Category: "))
                
                if category_choice == 1:
                    buy_items(vegetables, "Vegetables", current_user)
                elif category_choice == 2:
                    buy_items(fruits, "Fruits", current_user)
                elif category_choice == 3:
                    buy_items(plants, "Plants", current_user)
                elif category_choice == 4:
                    buy_items(others, "Tools", current_user)
                elif category_choice == 5:
                    show_cart(users[current_user]["cart"], current_user)
                elif category_choice == 6:
                    manage_items()  
                elif category_choice == 0:
                    print("Exiting the Categories Menu...")
                    break
                else:
                    print("Invalid Choice. Please Try Again.")
        elif choice == 2:
            farmar()
        elif choice == 3:
            customer_service()
        elif choice == 4:
            print("Thank You For Visiting Jr.Market!")
            break
        else:
            print("Invalid Choice. Please Try Again.")

if __name__ == "__main__":
    main_menu()
