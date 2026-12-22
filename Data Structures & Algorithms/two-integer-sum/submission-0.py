class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        no_idx_map = {}

        for idx, num in enumerate(nums):
            print(idx, num)
            if (target-num) not in no_idx_map:
                no_idx_map[num] = idx
            else:
                return sorted((idx, no_idx_map[target-num]))






        