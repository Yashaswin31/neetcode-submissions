class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prod = 1
        zero = 0
        for i in nums:
            if i == 0:
                zero += 1
            else:
                prod *= i
        if zero == 1:
            for i in nums:
                if i == 0:
                    output.append(prod)
                else:
                    output.append(0)
        elif zero > 1:
            output = [0 for i in nums]
        else:
            left = [1]
            right = [1]
            l = 1
            r = 1
            for i in range(len(nums)-1):
                l *= nums[i]
                r *= nums[len(nums) - i - 1]
                left.append(l)
                right.append(r)
            for i in range(len(left)):
                output.append(left[i] * right[len(left) -1- i])
        return output