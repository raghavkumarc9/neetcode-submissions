class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        current_max = float('-inf')
        if len(nums) == 1:
             return nums[0]

        max1 = 1
        min1 = 1
        for i in range(len(nums)):
            product_1 = nums[i] * max1
            product_2 = nums[i] * min1
            max1 = max(nums[i], product_1, product_2)
            min1 = min(nums[i], product_1, product_2)
            if max1>=current_max:
                current_max = max1
            # print(max1, min1)
           
        return current_max