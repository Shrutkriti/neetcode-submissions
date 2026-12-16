class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0

        seen = set()
        longest_substr = 0
        
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            curr_substr_len = right - left + 1
            longest_substr = max(longest_substr,curr_substr_len)
            seen.add(s[right])

        return longest_substr
