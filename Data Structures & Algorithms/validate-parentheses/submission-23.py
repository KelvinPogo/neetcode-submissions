class Solution:
    def isValid(self, s: str) -> bool:

        movemap = {
            ')' : '(', 
            '}' : '{',
            ']' : '['
        }
        
        chars = []
        for i in s:
            if i not in movemap:
                chars.append(i)
            else:
                if not chars:
                    return False
                else:
                    popped = chars.pop()
                    if movemap[i] == popped:
                        pass
                    else:
                        return False
        return chars == []


            

        