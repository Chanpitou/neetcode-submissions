class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            dic[num] = 1 + dic.get(num, 0)

        sorted_dic = sorted(dic.items(), key=lambda x: x[1], reverse=True)[:k]
        return [key for key, value in sorted_dic]