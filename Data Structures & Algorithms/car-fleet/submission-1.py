class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_detail = sorted(zip(position, speed), reverse=True)
        max_sec = 0
        ans = 0
        for p, s in sorted_detail:
            sec = (target - p) / s
            if max_sec < sec:
                ans += 1
                max_sec = sec
        return ans