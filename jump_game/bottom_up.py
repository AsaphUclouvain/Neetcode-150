from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [False] * n
        dp[n - 1] = True

        for i in range(n - 2, -1, -1):
            end = min(n - 1, i + nums[i])
            for j in range(end, i, -1):
                if dp[j]:
                    dp[i] = True
                    break
        return dp[0]

"""
The idea is simple. At every stage we ask the question: Can I reach the end from here ?

Exple: nums = [2,3,0,1,5]

dp = [False, False, False, False, True]

We start at the index 3: Can I reach the end from 3? yes ! because 3 + nums[3] >= 4 and dp[4] == True. We set dp[3] to True

We go to the index 2: Can I reach the end from 2? No! because there is no index between 2 and 2 + nums[2] where dp[index] = True

We go to the index 1: Can I reach the end from 1? yes! 1 + nums[1] >= 4 and dp[4] = True. We set dp[1] to True

We go to the index 0: Can I reach the end from 0? yes! 0 + nums[0] >= 1 and dp[1] = True. We set dp[0] to True

return dp[0]

Time Complexity: O(n^2)
Space Complexity: O(n)

"""