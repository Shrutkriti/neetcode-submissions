class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_count = Counter(nums)

        for n in nums_count:
            if nums_count[n] > 1:
                return True

        return False
            
        