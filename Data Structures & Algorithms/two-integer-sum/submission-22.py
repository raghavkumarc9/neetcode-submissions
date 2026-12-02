class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # best solution using a single iteration
        # so as we are iterating we can add the input will be target and value will be index
        store = {}
        for i in range(len(nums)):
            current_target = target-nums[i]
            if current_target in store.keys():
                return [store[current_target], i]
            store[nums[i]] = i
        
        return []