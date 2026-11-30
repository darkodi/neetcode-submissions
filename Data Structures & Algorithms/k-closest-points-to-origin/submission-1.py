class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for x, y in points:
            dist = x**2 + y**2 # no need to do sqrt for the distance
            distances.append([dist, x, y])
        # sort
        dis = sorted(distances) # O(nlogn)
        res = []
        for i in range(k):
            res.append(dis[i][1:])
        return res
        