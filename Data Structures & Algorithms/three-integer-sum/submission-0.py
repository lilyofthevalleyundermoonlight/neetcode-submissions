class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        sorted_nums = sorted(nums)
        for i, num in enumerate(sorted_nums):
            if i > 0 and sorted_nums[i] == sorted_nums[i-1]:
                continue
            left = i + 1
            right = len(sorted_nums) - 1
            target = -num
            while left < right:
                if sorted_nums[left] + sorted_nums[right] == target:
                    triplets.append([num, sorted_nums[left], sorted_nums[right]])
                    right -= 1
                    left += 1
                    while sorted_nums[left] == sorted_nums[left - 1] and left < right:
                        left += 1
                elif sorted_nums[left] + sorted_nums[right] > target:
                    right -= 1
                else:
                    left += 1
        return triplets