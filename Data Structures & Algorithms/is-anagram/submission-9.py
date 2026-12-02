class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ## solution 1 using sort 
        s_sort = sorted(s)
        t_sort = sorted(t)
        if len(s_sort) != len(t_sort):
            return False
        elif s_sort == t_sort:
            return True
        return False

