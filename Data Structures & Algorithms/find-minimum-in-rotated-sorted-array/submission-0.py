class Solution:
    def findMin(self, nums: List[int]) -> int:
        while len(nums) > 1:
            mid = len(nums) // 2
            left = nums[0:mid]
            right = nums[mid:]
            # if left[0] > right[-1]:
            #     nums = right
            # else:
            #     nums = left
            minLeft = min(left[0], left[-1])
            minRight = min(right[0], right[-1])
            if minLeft < minRight:
                nums = left
            else:
                nums = right
        return nums[0]