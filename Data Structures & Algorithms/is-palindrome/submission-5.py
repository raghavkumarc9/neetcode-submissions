class Solution:
    def isPalindrome(self, s: str) -> bool:
        # first step is to remove any space or punctuation
        if len(s) == 1:
            return True
        s = s.lower()
        s = re.sub(r"[^a-zA-Z0-9]","",s)
        
        starting_index = 0
        ending_index = len(s) - 1 
        while starting_index < ending_index: 
            if s[starting_index] == s[ending_index]:
                ending_index -=1
                starting_index +=1
            else:
                return False
        return True
            
                       