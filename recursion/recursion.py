from math import *

list[1,2,4,5,6,8]
target = 3
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        while low<=high:
            middle = (low+high) // 2

            if target < nums[middle]:
                high = middle - 1
            elif target > nums[middle]:
                low = middle + 1
            elif target == nums[middle]:
                return middle
            else:
                high = middle + 1
        return high


