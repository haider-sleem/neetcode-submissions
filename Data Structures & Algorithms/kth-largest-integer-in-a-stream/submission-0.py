
import heapq


class KthLargest:
    """Maintain the k largest elements in a stream of numbers.

    A min-heap stores the k largest elements seen so far.
    The root of the heap is the kth largest element.
    """

    def __init__(self, k: int, nums: List[int]):
        """Initialize the data structure with k and an initial list of numbers.

        Args:
            k: The position of the largest element to return.
            nums: The initial list of numbers.
        """
        self.k = k
        self.heap = []

        
        for num in nums:
            heapq.heappush(self.heap, num)
            # Keep only the k largest elements in the heap.
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        """Add a new number and return the kth largest element.

        Args:
            val: The new number to add.

        Returns:
            The kth largest element in the stream.
        """
        heapq.heappush(self.heap, val)

        # Remove the smallest element if the heap exceeds size k.
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

        return self.heap[0]
