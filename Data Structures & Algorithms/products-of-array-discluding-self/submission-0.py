class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        right = 1
        left = 1
        for i in range(0, len(nums)):
            res[i] *= left
            left *= nums[i]
        for j in range(len(nums) - 1, -1, -1):
            res[j] *= right
            right *= nums[j]
        return res