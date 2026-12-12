class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        set -> unique
        compare the length

        hashmap -> count of freq if we see something appear twice we return None
        """
        # set_nums = set(nums)
        # return not (len(set_nums) == len(nums))

        map_nums = {}

        for i in nums:
            if i not in map_nums.keys():
                map_nums[i] = 1
            else:
                return True
        return False



        