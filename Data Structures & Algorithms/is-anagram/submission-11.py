class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        sol 1: 
        - sort it and then compare it 
        o(nlogn)
        """
        s = "".join(sorted(s))
        t = "".join(sorted(t))
        return s==t
