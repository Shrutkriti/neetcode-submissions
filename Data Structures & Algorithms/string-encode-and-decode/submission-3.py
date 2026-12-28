class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += "".join(str(len(s))+ "#"+s)
        print(encoded_string)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        res= []
        i = 0

        while i < len(s):
            hash_idx = s.index("#",i)
            # print("hash_idx", hash_idx)
            length = int(s[i:hash_idx])
            i = hash_idx + 1 + length # i reset at next word start
            res.append(s[hash_idx+1:i])

        return res


