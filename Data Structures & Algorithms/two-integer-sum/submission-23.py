class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store_dict = {} 
        for i in range(len(nums)):
            current_target = target - nums[i]
            if current_target in store_dict.keys():
                return [store_dict[current_target],i]
            store_dict[nums[i]] = i 
        return []