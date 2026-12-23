class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        no_idx_map = {}
        for idx, num in enumerate(nums):
            if (target-num) in no_idx_map:
                # as map index is always smalled as it is seen earlier
                return [no_idx_map[target-num], idx]  
            no_idx_map[num] = idx
                
                






        