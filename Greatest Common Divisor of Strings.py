class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        else:
            n1, n2 = len(str1), len(str2)
            limit = min(n1, n2)
        
        for L in range(limit, 0, -1):
            if n1 % L != 0 or n2 % L != 0:
                continue
            cand = str1[:L]
            if self.is_made_of(str1, cand) and self.is_made_of(str2, cand):
                return cand
        return ""

    @staticmethod
    def is_made_of(s: str, p: str) -> bool:
        if len(s) % len(p) != 0:
            return False
        return p * (len(s) // len(p)) == s
    

s = Solution()
print(s.gcdOfStrings("ABCABC", "ABC")) 

#Alternative
from math import gcd

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # impossibility check
        if str1 + str2 != str2 + str1:
            return ""
        # largest valid base length
        k = gcd(len(str1), len(str2))
        return str1[:k]