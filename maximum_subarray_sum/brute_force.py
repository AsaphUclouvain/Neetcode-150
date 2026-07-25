from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = nums[0]
        for i in range(len(nums)):
            curSum = 0
            for j in range(i, len(nums)):
                curSum += nums[j]
                maxSum = max(maxSum, curSum)
        return maxSum


"""
Stupidly try all possible subarray:

Time Complexity: O(n^2)
Space Compexity: O(1)

"""