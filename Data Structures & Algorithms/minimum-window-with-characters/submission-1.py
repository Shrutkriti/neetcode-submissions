class Solution:
    def minWindow(self, s: str, t: str) -> str:

        start = 0
        window = Counter()
        t_map = Counter(t)
        char_count = 0
        need = len(t_map)
        min_subs_len = float('infinity')
        min_subs = ""

        for end in range(len(s)):
            ch = s[end]
            window[ch] +=1
            # print(ch, t_map)
            # checking if ch in s exists in t and have same count
            if ch in t_map and window[ch] == t_map[ch]:
                char_count +=1
            
            # print(char_count, need)
            # frequency matched, then find minimum string
            while char_count == need:
                if end-start+1 < min_subs_len:
                    min_subs_len = end-start+1
                    min_subs = s[start:end+1]
                # print(min_subs)
                lc = s[start]
                window[lc] -= 1
                start +=1

                if lc in t_map and window[lc] < t_map[lc]:
                    char_count -=1

        return "" if min_subs_len == float('infinity') else min_subs

                

            







            



        