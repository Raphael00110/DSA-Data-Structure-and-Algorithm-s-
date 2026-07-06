import os
import sys

# Firstly to get all the files and size we make a function which takes the file path as the parameter.
# Make a variable "total_size" to store the total size of the file and make a list "all_file" to store all the files inside that location.
# try if theres no error set n to the all the files inside the path except if theres an error return empty list and continue.
# make a loop for every item inside the loop we loop through n make a variable "full_path" and set it equal to 
# the join of path and the item. for example if the path is C:\Users\Admin\Desktop and item is img.jpg 
# we join them together to create C:\Users\Admin\Desktop\img.jpg. after that we print the full path and append it to all_file list.
# at we increment size by getting the size of full_path. elif full_path is a folder we set 2 varibles that 
# catches the return value which is retured when we apply recursion by calling file_researcher of the subfile inside the path 
# as the full_path is a subfile at the moment it reached the elif clause we know its a file thats why.
# Note: (the sequence of total size ans all file should be equal to that of the sequence of subsize ans subfile (result catcher variables))
# So with recursion the function keeps calling itself if it reaches a folder inside another folder and so on it 
# keeps checking that file aswell untill all files and data inside the path is checked this behavior can be called a Desicion Tree.
# after that we add the sub size to the total size and extend the all_file list with the sub_file 
# at the end we return total_size and all_file.

def file_researcher(path):
    total_size = 0
    all_file = [] 

    try:
        n = os.listdir(path)
    except PermissionError:
     return 0, []
    
    for item in n: 
         full_path = os.path.join(path, item)
         if os.path.isfile(full_path):
            print(f"File Found {full_path}")
            all_file.append(full_path)
            total_size += os.path.getsize(full_path)
         elif os.path.isdir(full_path):
                sub_size, sub_file = file_researcher(full_path)
                total_size += sub_size
                all_file.extend(sub_file)     

    return total_size, all_file
# We make a function to display it in a good format. It takes path and indent as parameters
# as the previous function we check (try) if we have permission for this file if so thats good if not return an empty list.
# again we set full_path and join path and item with it and if full path is a file we print it using indent(empty space + |-- and then the item)
# elif if its a path we print indent = [+] and them the item and a front slash and then we print the full path and indent + extra spacing
def print_tree(path, indent=""):
    try:
        n = os.listdir(path)
    except PermissionError:
     return
    
    
    for item in n:
        full_path = os.path.join(path,item)
        if os.path.isfile(full_path):
            print(indent + "|-- " + item)
        elif os.path.isdir(full_path):
            print(indent + "[+] " + item + "/")
            print_tree(full_path, indent + "    ")


if __name__ == "__main__":

    while True:
    
        p = input("Enter Path: ").strip(' "\'')
       
        if os.path.exists(p):
            break
            
        print(f"Error: The path '{p}' could not be found. Please try again.\n")

    print("\n--- Starting File Researcher Scans ---")
    size, files = file_researcher(p)
    print("\n--- Visual Tree Structure ---")
    print_tree(p)
    print("\n--- Execution Summary ---")
    print(f"Total Files Found: {len(files)}")
    print(f"Total Directory Size: {size/1e6:.2f} MB")
