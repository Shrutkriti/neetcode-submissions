class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) <1:
            return 0

        nums.sort()
        res = []
        longest_streak = 1
        curr_streak = 1
        
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                continue
            if nums[i] - nums[i-1] == 1:
                curr_streak +=1
            else:
                curr_streak =1. # rest if diff is larger than 1, we have to search for next number
            longest_streak = max(curr_streak, longest_streak)

        return int(longest_streak) 



        