class Solution:
    def trap(self, height: List[int]) -> int:
        #two pointers + verificador de espacos nulos l and r e vazio ou gap l = 3 e r = 3 entre l e r temos 2 quadrados de valor 1 
        if not height: return 0

        l,r = 0, len(height) - 1
        MaxL = height[l]
        MaxR = height[r]
        res = 0

        while l < r:
            if MaxL < MaxR:
                l += 1
                MaxL = max(MaxL, height[l])
                res += MaxL - height[l]
            else:
                r -= 1
                MaxR = max(MaxR, height[r])
                res += MaxR - height[r]
        return res