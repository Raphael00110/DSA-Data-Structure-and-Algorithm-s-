"""
  takes a an array and target as input sets 3 lists low high and middle and if target is greater than middle then
  set low as middle plus 1 if target is less than middle then we should set high = middle minus 1 
  else we return middle if theres no match we return -1

    Time Complexity:
        O(log n)

    Space Complexity:
        O(1)
"""


arr = [1,2,3,4,5,6,7,8,9,10]
target = int(input("Enter Target: "))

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


result = binary_search(arr, target)

if result != -1:
    print("Target Found! at index: ", result, "\nExact Value:", arr[result])
else:
    print("Target not found in the list!")
