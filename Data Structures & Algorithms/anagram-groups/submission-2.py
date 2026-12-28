class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        if len(strs) ==1:
            return [strs]

        anagrams_map = defaultdict(list)
    
        for s in strs:
            sorted_st = "".join(sorted(s))
            anagrams_map[sorted_st].append(s)

        return list(anagrams_map.values())

        

        