import heapq



class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """Return the kth largest element in an unsorted list.

        Maintain a min heap containing the k largest elements.
        The smallest element in the heap is the kth largest overall.

        Args:
            nums: A list of integers.
            k: The position of the largest element to find.

        Returns:
            The kth largest element in nums.

        Time Complexity:
            O(n log k), where n is the length of nums.

        Space Complexity:
            O(k), for storing the heap.
        """
        heap = []

        for num in nums:
            # Add the current number to the min heap.
            heapq.heappush(heap, num)

            # Keep only the k largest elements in the heap.
            if len(heap) > k:
                heapq.heappop(heap)

        # Return the smallest element among the k largest elements.
        return heap[0]