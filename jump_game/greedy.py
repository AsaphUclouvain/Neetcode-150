from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0

"""
We go from the back considering the last index as our first goal.
For each index, the goal is set to that index if that index can jump to the goal.

Expl: nums = [2,3,1,1,5]

index
goal = 4

Can we reach the goal from index 3 ? 
Yes because 3 + nums[3] >= 4
So we update goal to 3

update: goal = 3

Can we reach the goal from index 2?
Yes, because 2 + nums[2] = 3 >= goal

update: goal = 2

Can we reach the goal from index 1?
Yes, because 1 + nums[1] = 4 >= goal

update: goal = 1

Can we reach the goal from index 0?
Yes, because 0 + nums[0] = 2 >= goal

update: goal = 0

We return True

Time complexity: O(n)
Space complexity: O(1)
"""