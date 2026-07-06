# firstly we create a loop and loop through all the indexes except the last one will ultimately be the largest.
# then we set the minimum index to i which is the first in the list. 
# Then we create another loop that starts from the the very next minimum index which is i so i + 1 
# In the second loop we're checking if the minimum number is great than the next number in the list (j).
# if it is then minimum is j.
# at last without creating a new list of new variable we'll swap the the numbers using tuple unpacking.
# at first the computer checks the right side for example minimum value is 5 and numbers[i] has the value 10.
# then because of the assignment operator the computer takes it snapshot and replaces it.
# the first element from the right side of the (=) goes to the first index pointer in the left side.
# then the second element in the right side gets saved at the index pointer of the  second element of the left side.


def selection_sort(numbers):
    for i in range(len(numbers) - 1):
         min_index = i

         for j in range(i + 1, len(numbers)):
            if numbers[min_index] > numbers[j]:
                min_index = j
                
         numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    return numbers
# Time Complexity: O(n^2) as we have 2 loops and the worst case is O(n^2) as well.
# Space Complexity: O(1) as we are not creating any new lists or variables.
lst = [3,5,2,7,9,78,1,452,921,12]
sorted = selection_sort(lst)
print(sorted)
