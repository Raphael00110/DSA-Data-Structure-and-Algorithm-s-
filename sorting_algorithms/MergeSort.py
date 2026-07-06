
# first of all we check if the list has single value or its empty if so we result the list
# else we get the middle value of the list
# after that we get the left and right value of the list we use the slicing operator to get the value till in left variable middle and till the end from middle in right variable (Not including middle in left but include in right)
# we use recursion to recall the divide function again so it keeps slicing till it reaches single value lists
# at the end we call the merge function and pass the sorted lists


def divide(list):
    if len(list) <=1:
        return list
    else:
        middle = len(list) // 2
        left = list[:middle]
        right = list[middle:]
        Lsorted = divide(left)
        Rsorted =divide(right)
        return merge(Lsorted,Rsorted)
    

# we make a new list for the result and use i for the left valued and j for the right
# we keep running until there are values in the list
# if the value in i (left) is less than the value in j (right) then append the value of i to the new list result and increment i by 1 to move to the next value
# else this means value in j's list is smaller so we append it to the result list and increment j by 1 to move to the next value
# note:  (i and j stores the pointer not that actual value for this reason you need to point i,j to thier respected lists)
# return the whole result and we add both lists to it in case if there are any remaining values if not its empty so no problem


def merge(Lsorted,Rsorted):
    result = []
    i = 0
    j = 0

    while i < len(Lsorted) and j < len(Rsorted):
        if Lsorted[i] <   Rsorted[j]:
            result.append(Lsorted[i])
            i+=1
        else:
            result.append(Rsorted[j])
            j+=1
    return result + Lsorted[i:] + Rsorted[j:]



# Time Complexity O(nlogn) as it divides the problem in half logn levels and takes O(n) time to merge the two halves
# Space Complexity O(n) as we are creating a new list to store the result

z = [4,6,1,8,3,0,3,5,3,8,27,3,7,46,9,4,51,99,241,712,999,231]
sorted_list = divide(z)
print(sorted_list)