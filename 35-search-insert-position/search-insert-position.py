class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if target > nums[len(nums) - 1]:
                return len(nums)

            elif nums[i] == target:
                return i 

            elif nums[i] > target:
                return i
           
        