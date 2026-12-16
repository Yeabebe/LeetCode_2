from typing import list           

class Solution:
    def validSquare(self, p1: list[int], p2: list[int],
                    p3: list[int], p4: list[int]) -> bool:

        points = [p1, p2, p3, p4]

        def distance(a, b):
            return ((a[0] - b[0]) ** 2 +
                    (a[1] - b[1]) ** 2)

        distances = []

        # Calculate all 6 pairwise distances
        for i in range(4):
            for j in range(i + 1, 4):
                distances.append(distance(points[i], points[j]))

        distances.sort()

        # 4 equal sides, 2 equal diagonals
        return (
            distances[0] > 0 and
            distances[0] == distances[1] ==
            distances[2] == distances[3] and
            distances[4] == distances[5] and
            distances[4] == 2 * distances[0]
        )
