class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        self.sz = 0
        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        if self.sz < self.k:
            heapq.heappush(self.heap, val)
            self.sz += 1
        elif val > self.heap[0]:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
        
        return self.heap[0]
