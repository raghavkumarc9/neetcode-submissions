class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        iterate through the string and as we find duplicates we remove the item 
        """
        l = 0
        curr_set = set()
        max_len = 0
        for r in range(len(s)):
            while s[r] in curr_set:
                curr_set.remove(s[l])
                l += 1
            curr_set.add(s[r])
            max_len = max(max_len, r-l +1)
        return max_len