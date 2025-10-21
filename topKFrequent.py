from collections import Counter
import heapq

def topKFrequent(nums, k):
    count = Counter(nums)
    heap = []
    for num, freq in count.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)
    result = [num for freq, num in heap]
    result.sort(reverse=True)
    return result

print(topKFrequent([1,1,1,2,2,3,3,3,3], 2))
