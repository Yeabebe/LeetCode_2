from typing import list
class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:

        index_map = {name: i for i, name in enumerate(list1)}

        min_sum = float('inf')
        result = []

        for j, name in enumerate(list2):

            if name in index_map:
                index_sum = index_map[name] + j

                if index_sum < min_sum:
                    min_sum = index_sum
                    result = [name]

                elif index_sum == min_sum:
                    result.append(name)

        return result
