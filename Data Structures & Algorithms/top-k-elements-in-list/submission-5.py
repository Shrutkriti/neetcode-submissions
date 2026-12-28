class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # need bucket sort for optimal 0(n) solution
        count = {}
        freq = [[] for _ in range(len(nums)+1)] # need bucket for n ele
        # print("freq", freq)

        for n in nums:
            count[n] = count.get(n,0)+1

        for num, count in count.items():
            freq[count].append(num) # index is count and values is num that appears that many times.

        # iterating in reverse in freq map to get k most freq ele
        res= []
        # print("filled freq map ", freq)
        for c in range(len(nums), 0, -1):
            num_list = freq[c]
            for num in num_list:
                res.append(num)
                if len(res) == k:
                    return res


        
        
            



        
        

        

        