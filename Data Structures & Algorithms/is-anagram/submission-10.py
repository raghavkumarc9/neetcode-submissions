class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ## using hashmap to solve this 
        sorted_s = sorted(s)
        sorted_t = sorted(t)
        return sorted_s==sorted_t