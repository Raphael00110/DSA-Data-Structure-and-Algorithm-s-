# firstly we check the base case if the len of the list is 1 or less we return the list as theres no need for sorting.
# else we make 3 lists and a variable called pivot which is the reference point
# its used to puts lower than values in lower list and higher than values in higher list.
# we create a loop the index i through the len of array.
# if the value of the index i is less than the pivot then append it to the lower list.
# elif if its equal append it to the equal list
# and if its higher append to higher.
# lastly we call all the sublists using recursion to thier own respected functions.
# first we call quick sort on lower list it keeps looping and appending until the base case is reached which just returns the final sorted lowered values.
# we plus the lower value by equal and then we plus then by again calling quicksort on higher it keeps appending to the higher list until the base case is reaching.
# at the end the final sorted list is returned

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        higher = []
        lower = []
        equal = []
        pivot = arr[len(arr) // 2]
        for i in range (len(arr)):
            if arr[i] < pivot:
                lower.append(arr[i])
            elif arr[i] == pivot:
                equal.append(arr[i])
            else:
                higher.append(arr [i])
        return quick_sort(lower) + equal + quick_sort(higher)
    
# Time Complexity: O(n log n) as it divides the problem but the worst case is O(n^2)
# because if the pivot is the highest or the lowest value. thats why merge sort is stable.
# Space Complexity: O(n) this is the worst case as the best case is O(logn) with proper tail calling

r = [4,3,7,3,5,1,9,33,52,12]
sorted = quick_sort(r)
print(sorted)