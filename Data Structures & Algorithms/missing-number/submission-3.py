class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # using gauss sum algorithm 
        sum = 0
        for i in nums:
            sum += i
        #total sum if no num is missing 
        gt_sum = (len(nums) * (len(nums)+1)) // 2
        return gt_sum - sum
