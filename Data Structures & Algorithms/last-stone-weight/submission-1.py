class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = [-stone for stone in stones]
        heapq.heapify(maxheap)

        while len(maxheap) > 1:
            largest = -heapq.heappop(maxheap)
            second_largest = -heapq.heappop(maxheap)
            if largest > second_largest:
                heapq.heappush(maxheap, -(largest - second_largest))
        
        if len(maxheap) == 1:
            return -maxheap[0]
        else:
            return 0