class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix = 1

        for i in range(len(nums)):
            res[i] *= prefix
            # print("res[i]", res)
            prefix *= nums[i]
            # print("prefix", prefix)

        postfix = 1

        for j in range(len(nums)-1, -1, -1):
            res[j] *= postfix
            # print("res[j]", res, j)
            postfix *= nums[j]
            # print("postfix", postfix)

        return res