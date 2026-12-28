class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq_map = {}

        for n in nums:
            freq_map[n] = freq_map.get(n,0)+1
        
        res = sorted(freq_map.keys(), key=freq_map.get, reverse=True)
       
        return res[:k]
            



        
        

        

        