class Solution:
    # 1 1
    # 2 2
    # 3 3.   2
    # (2,2) (3, 3)
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n_count = Counter(nums)

        min_heap = []
        for n, c in n_count.items():
            heapq.heappush(min_heap, (c, n))
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        return [n for c, n in min_heap]



        