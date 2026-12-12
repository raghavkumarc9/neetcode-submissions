class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        sol 1: 
        - sort it and then compare it 
        o(nlogn), o(n)

        sol 2: 
        - hash maps, add the freq, and compare them
        """
        # s = sorted(s)
        # t = sorted(t)
        # return s==t

        if len(s)!=len(t):
            return False

        map_s = {}
        map_t = {}

        for i in range(len(s)):
            if s[i] not in map_s.keys():
                map_s[s[i]] = 1
            elif s[i] in map_s.keys():
                map_s[s[i]] +=1
            if t[i] not in map_t.keys():
                map_t[t[i]] = 1
            else:
                map_t[t[i]] +=1
        
        return map_s == map_t


