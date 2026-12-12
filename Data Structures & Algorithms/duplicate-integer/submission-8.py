class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        set -> unique
        compare the length
        """
        set_nums = set(nums)
        return not (len(set_nums) == len(nums))

        