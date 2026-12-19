class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        freq = [0]*26
        for t in tasks:
            freq[ord(t) - ord('A')] += 1
        heap = []
        for i, v in enumerate(freq):
            if v > 0:
                heapq.heappush(heap, -v)
        q = deque([])
        while heap or q:
            time += 1
            if heap:
                topfreq = -heapq.heappop(heap)
                if topfreq > 1:
                    topfreq -= 1
                    q.append((topfreq, time + n + 1))
            if q and q[0][1] == time + 1:
                heapq.heappush(heap, -q.popleft()[0])
        return time
            

