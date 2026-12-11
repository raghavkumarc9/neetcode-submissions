class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        we can compute running compute in both the directions, 
        a1 = left to right
        a2 = right to left
        output: 
        output[i] = a1[i-1] * a2[i+1]

        """
        if len(nums) ==1:
            return nums
        a1 = [1]*len(nums)
        a1_compute = 1
        a2_compute = 1
        for i in range(len(nums)):
            a1_compute *= nums[i]
            a1[i] = a1_compute
        
        for j in range(len(nums)-1, -1, -1):
            a2_compute *= nums[j]
            nums[j] = a2_compute

        for i in range(len(nums)):
            if i == 0:
                nums[i] = nums[i+1]
            elif i == len(nums)-1:
                nums[i] = a1[i-1]
            else:
                nums[i] = a1[i-1] * nums[i+1]
   
        return nums
        

        