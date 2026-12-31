class Solution:
    def search(self, nums: List[int], target: int) -> int:
        seen = {}
        mid = len(nums) // 2
        left = 0
        right = len(nums) - 1
        while mid not in seen:
            seen[mid] = nums[mid]
            for idx in [left, mid, right]:
                if nums[idx] == target:
                    return idx
            leftDist = min(abs(nums[left] - target), abs(nums[mid - 1] - target))
            rightDist = min(abs(nums[mid] - target), abs(nums[right] - target))
            if inLeft := leftDist < rightDist:
                right = mid
            else:
                left = mid
            mid = (left + right) // 2
        return mid if nums[mid] == target else -1       