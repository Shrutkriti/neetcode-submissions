# substrings (continuous characters with no gap ) - sliding window
# subsequence - sub strings in order but gap allowed - two pointers
from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_map = Counter(s1)
        window = Counter()
        start = 0
        
        for end in range(len(s2)):
            window[s2[end]] +=1

            if end-start+1 > len(s1):
                window[s2[start]] -= 1
                if window[s2[start]] == 0:
                    del window[s2[start]]
                start +=1

            if window == s1_map:
                return True

        return False



        