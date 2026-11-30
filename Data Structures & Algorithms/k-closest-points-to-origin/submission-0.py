from math import sqrt
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        self.points = points
        self.k = k
        lst = []
        for point in points:
            x, y = point[0], point[1]
            point_distance = sqrt((x - 0)**2 + (y - 0)**2)
            point_tuple = (point_distance, point)
            lst.append(point_tuple)
        result = []
        lst = sorted(lst)
        for num in range(k):
            result.append(lst[num][1])
        return result