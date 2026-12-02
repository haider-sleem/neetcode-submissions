import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        nodes = defaultdict(list)
        for source_node, target_node, time in times:
            nodes[source_node].append((target_node, time))
        MinHeap = [(0, k)]
        visited = set()
        max_delay = 0
        while MinHeap:
            time, node = heapq.heappop(MinHeap)
            if node in visited:
                continue
            visited.add(node)
            max_delay = max(max_delay, time)
            for n1, t1 in nodes[node]:
                if n1 not in visited:
                    heapq.heappush(MinHeap, (time+t1, n1))
        return max_delay if len(visited) == n else -1



        