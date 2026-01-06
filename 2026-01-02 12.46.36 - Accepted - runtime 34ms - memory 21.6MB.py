class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Sort by distance squared (no need for sqrt)
        points.sort(key=lambda p: p[0]**2 + p[1]**2)
        return points[:k]