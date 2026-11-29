import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for weight in stones:
            heapq.heappush(heap, -weight)
        while len(heap) > 1:
            first = - heapq.heappop(heap)
            second = - heapq.heappop(heap)
            new_weight = first - second
            if new_weight > 0:
                heapq.heappush(heap, -new_weight)
        if len(heap) == 0:
            return 0
        return -heap[0]            
        
        
    
    