from typing import list           

class Solution:
    def arrayNesting(self, nums: list[int]) -> int:
        visited = set()
        longest = 0

        for i in range(len(nums)):
            count = 0
            while i not in visited:
                visited.add(i)
                i = nums[i]
                count += 1

            longest = max(longest, count)

        return longest