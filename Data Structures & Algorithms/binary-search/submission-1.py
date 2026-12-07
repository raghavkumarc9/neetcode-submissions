class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            med = ((left + right) + 1) // 2
            print(med)
            if nums[med] == target:
                return med
            elif nums[left] != target:
                left += 1
            elif nums[right] != target:
                right -= 1
        return -1
