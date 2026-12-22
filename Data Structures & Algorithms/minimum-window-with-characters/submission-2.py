class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_map = Counter(t)
        window = {}
        start = 0
        distinct_needed = len(t_map)
        len_substr_formed = 0
        max_len = float('infinity')
        substr_formed = ""

        for end in range(len(s)):
            ch = s[end]
            window[ch] = window.get(ch, 0) + 1
            if ch in t_map and window[ch] == t_map[ch]:
                len_substr_formed +=1
                # print(len_substr_formed, len_substr_formed)

            while distinct_needed == len_substr_formed:
                if end-start+1 < max_len:
                    max_len = end-start+1 
                    substr_formed = s[start:end+1]
                #print(substr_formed)
                left_ch = s[start]
                window[left_ch] -= 1
                start +=1
                #print("after moving start",s[start:end+1])
                if left_ch in t_map and window[left_ch] < t_map[left_ch]:
                    len_substr_formed -=1
                    #print("here len_substr_formed", len_substr_formed)

        return substr_formed

        






    


        