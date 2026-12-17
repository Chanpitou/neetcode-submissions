class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dic_s, dic_t = {}, {}
        for c in range(len(s)):
            dic_s[s[c]] = dic_s.get(s[c], 0) + 1
            dic_t[t[c]] = dic_t.get(t[c], 0) + 1
        
        for key in dic_s:
            if dic_s[key] != dic_t.get(key, 0):
                return False
        return True