class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # this is a variable window problem
        # hint : we use a seen set
        left = 0
        seen = set()
        res = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            res = max(res, right - left + 1)

        return res
            
            # if 
                #if s[right] not in seen:
                    #seen.add(s[right])
                    #right += 1
                #else:
                    #if len(s[left:right]) > max:
                        #max = len(s[left:right])
                        #left = right
                        #seen = set()
        #return max
                    
            


