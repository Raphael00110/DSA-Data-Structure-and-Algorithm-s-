import time
import csv

def file(csv_file):
        
        with open(csv_file, mode = "r", newline ="") as file:
            reader = csv.reader(file)
            arr = []
            for row in reader:
                if row: 
                    arr.append(int(row[0]))
        return arr

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        middle = (low + high) // 2
        if target > arr[middle]:
            low = middle + 1
        elif target < arr[middle]:
            high = middle - 1
        else:
            return middle
    return -1


arr = file("100000.csv")

start = time.perf_counter()
r = linear_search(arr, 803)
end = time.perf_counter()

print(f"Linear Result: {r}")
print(f"Linear execution time: {end - start:.9f} seconds")

start = time.perf_counter()
r = binary_search(arr, 803)
end = time.perf_counter()

print(f"Binary Result: {r}")
print(f"Binary execution time: {end - start:.9f} seconds")
