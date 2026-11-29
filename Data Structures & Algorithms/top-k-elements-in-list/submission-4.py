import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = Counter(nums)
        return list(key for key, value in heapq.nlargest(k, dic.items(), key=lambda x: x[1]))