class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        if len(strs) ==1:
            return [strs]

        anagrams_map = {}
        res = []
    
        for s in strs:
            sorted_st = "".join(sorted(s))
            if sorted_st not in anagrams_map:
                anagrams_map[sorted_st] = [s]
            else:
                anagrams_map[sorted_st].append(s)
        
        for values in anagrams_map.values():
            res.append(values)

        return res

        

        