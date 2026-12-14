class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        def helper(f: str) -> dict:
            
            d = {}
            for i in range(len(f)):
                if f[i] not in d:
                    d[f[i]] = 0
                else:
                    d[f[i]] += 1
            return d
        
        return helper(s) == helper(t)

        
        