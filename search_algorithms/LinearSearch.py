import os

name = []    
prompt = ""

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def start():
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'

    print(f"{BOLD} Welcome to the name database!. {RESET}")
    input("\n (press any key to continue.)")
    clear_screen()

def askfile():
    global name
    z = False
    while z is False:
        filename = input("Enter File name: ")
        try:
            with open (filename, "r") as file:
                name = file.read().splitlines()
                z = True
        except Exception as err:
            print(err)
            input("Press any key to Continue... ")
            clear_screen()

def askname():
    global prompt
    f = False
    while f is False:
        prompt = input("Enter a Name: ").lower().strip()
        
        if prompt == "":
            print("Please enter a name! (Cannot be empty)")
            input("\nPress Enter to try again...")
            clear_screen()
            f = False
            continue 

        has_digit = False
        for char in prompt:
            if char.isdigit():
                has_digit = True
                break  

        if has_digit:
            print("Please enter a name! (No numbers allowed)")
            input("\nPress Enter to try again...")  
            clear_screen()
            f = False
        else:
            f = True

# In linear search we loop through the entire list and check if the target is
# present in the list or not. if its present we return the index of the target
# else we return -1
# Run Time Complexity: O(n)
# Space Complexity: O(1)

def linear_search():
    for n in name:
        parts = n.split(",")
        if len(parts) >= 4:
            emp_id = parts[0].strip()
            emp_name = parts[1].strip()
            emp_dept = parts[2].strip()
            emp_role = parts[3].strip()

            if prompt in emp_name.lower():
                clear_screen()
                print("===================================")
                print("         EMPLOYEE FOUND            ")
                print("===================================")
                print(f"ID:         {emp_id}")
                print(f"Name:       {emp_name.title()}")
                print(f"Department: {emp_dept.title()}")
                print(f"Role:       {emp_role.title()}")
                print("===================================")
                break
    else:
        clear_screen()
        print("❌ Not Found!")


start()

askfile() 

askname()

linear_search() 
