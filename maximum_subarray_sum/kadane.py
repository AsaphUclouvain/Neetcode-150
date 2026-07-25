from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curSum = nums[0]
        maxSum = nums[0]
        for i in range(1, len(nums)):
            curSum = max(nums[i], curSum + nums[i])
            maxSum = max(maxSum, curSum)
        return maxSum

"""
As an subarray is continuous every element either be added to the current sum or be the first element of a new subarray.

Exple: nums = [-2, -1, 2, 5]

we start with:
curSum = -2
maxSum = -2

i = 1: We can either add nums[1] to curSum or begin a new array
As nums[1] > curSum + nums[1], we set curSum = nums[1] = -1
So maxSum = -1

i = 2: 
As nums[2] > curSum + nums[2], we set curSum = nums[2] = 2
So maxSum = 2

i = 3:
As nums[3] < curSum + nums[3], we set curSum = curSum + nums[3] = 7
maxSum =  7

Time Complexity: O(n)
Space Complexity: O(1)
"""