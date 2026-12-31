class Solution:
    def search(self, nums: List[int], target: int) -> int:
        seen = {}
        mid = len(nums) // 2
        left = 0
        right = len(nums) - 1
        while mid not in seen:
            seen[mid] = nums[mid]
            # if right - mid == 1:
            #     if nums[mid] == target:
            #         return mid
            #     if nums[right] == target:
            #         return right
            for idx in [left, mid, right]:
                if nums[idx] == target:
                    return idx
            if min(abs(nums[left] - target), abs(nums[mid - 1] - target)) < min(abs(nums[mid] - target), abs(nums[right] - target)):
                right = mid
            else:
                left = mid
            mid = (left + right) // 2
        return mid if nums[mid] == target else -1
        # make idx half
        # if min(abs(left[0]-target), abs(left[-1]-target) < than that of right
        # then keep left then subtract half of last nums or curr
        # if keep right, then add half of last nums or curr
        # alt instead of reassigning nums to left or right, just use original array and simply change idx
        