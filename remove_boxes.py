from functools import lru_cache
from typing import list   

class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        @lru_cache(None)
        def dp(l, r, k):
            if l > r:
                return 0

            while l < r and boxes[l] == boxes[l + 1]:
                l += 1
                k += 1

            # Remove the current group now
            res = (k + 1) ** 2 + dp(l + 1, r, 0)

            # Try merging with later boxes of the same color
            for i in range(l + 1, r + 1):
                if boxes[i] == boxes[l]:
                    res = max(
                        res,
                        dp(l + 1, i - 1, 0) + dp(i, r, k + 1)
                    )

            return res

        return dp(0, len(boxes) - 1, 0)