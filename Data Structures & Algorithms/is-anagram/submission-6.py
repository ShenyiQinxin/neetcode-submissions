class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_counter = {} 
        # t_counter = {}, {}

        for c in s:
            s_counter[c] = s_counter.get(c, 0) + 1
        # for c in t:
        #     t_counter[c] = t_counter.get(c, 0) + 1
        for c in t:
            if not s_counter.get(c):
                return False
            else:
                s_counter[c] -= 1
        return True
             

        

        