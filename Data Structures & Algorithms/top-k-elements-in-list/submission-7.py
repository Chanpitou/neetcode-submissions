class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            dic[num] = 1 + dic.get(num, 0)
        
        ans = sorted(dic.items(), key=lambda x: x[1], reverse=True)[0:k]
        return [value for value, key in ans]