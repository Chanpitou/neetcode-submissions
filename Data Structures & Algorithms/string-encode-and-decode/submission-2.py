class Solution:

    def encode(self, strs: List[str]) -> str:
        curr = []
        for s in strs:
            n = len(s)
            curr.append(f"{n}#{s}")
        return "".join(curr)

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        while i < len(s):
            j = s.find('#', i)
            length = int(s[i:j])
            start = j+1
            ans.append(s[start:start+length])
            i = start + length
        return ans