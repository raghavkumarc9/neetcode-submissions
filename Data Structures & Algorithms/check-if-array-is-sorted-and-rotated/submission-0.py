class Solution:
    def check(self, nums: List[int]) -> bool:
        spike = 0
        
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                spike += 1 
        
        if nums[-1] > nums[0]:
            spike += 1
        
        return spike<=1

    
        