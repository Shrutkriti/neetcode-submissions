class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start = 0
        freq = {}
        max_length = 0
        max_freq = 0


        for end in range(len(s)):
            freq[s[end]] = freq.get(s[end], 0) + 1
            max_freq = max(max_freq, freq[s[end]])
            
            # window - max_freq = replacement
            while end-start+1 - max_freq > k:
                freq[s[start]] -=1
                start +=1
            max_length = max(max_length,end-start+1)

        return max_length






        