
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """Return the k points closest to the origin.

        Use a max heap to keep only the k closest points.
        Negative squared distances simulate a max heap using heapq.

        Args:
            points: A list of points represented as [x, y].
            k: The number of closest points to return.

        Returns:
            A list containing the k closest points.

        Time Complexity:
            O(n log k), where n is the number of points.

        Space Complexity:
            O(k), for storing the heap.
        """
        heap = []

        for point in points:
            x, y = point
            point_distance = x ** 2 + y ** 2

            # Negative distance makes the largest distance come out first.
            point_tuple = (-point_distance, point)
            heapq.heappush(heap, point_tuple)

            # Keep only the k closest points.
            if len(heap) > k:
                heapq.heappop(heap)

        result = []

        for _ in range(k):
            result.append(heapq.heappop(heap)[1])

        return result
