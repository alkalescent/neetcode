class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zeros = 0
        for num in nums:
            if num:
                prod *= num
            else:
                zeros += 1
        
        output = []
        for num in nums:
            if zeros == 0:
                output.append(prod // num)
            elif zeros == 1:
                output.append(0 if num else prod)
            else:
                output.append(0)
        return output