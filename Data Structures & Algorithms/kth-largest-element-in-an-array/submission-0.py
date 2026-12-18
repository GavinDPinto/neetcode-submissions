class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # using a min heap of size k(+1)
        heap = []
        heapq.heapify(heap)
        for n in nums:
            heapq.heappush(heap, n)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]