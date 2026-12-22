import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for stone in stones:
            heapq.heappush(heap, -stone)
        while len(heap) > 1:
            val = heapq.heappop(heap) - heapq.heappop(heap)
            if val != 0:
                heapq.heappush(heap, val)
        return 0 if len(heap) == 0 else -heapq.heappop(heap)