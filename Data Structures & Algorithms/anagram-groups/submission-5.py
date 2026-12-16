class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # def isAnagram(s : str, t : str) -> Bool:

            # if len(t) != len(s):
                #return False
            
            #def anagramDecomp(t: str)
                #d = {}
                #for i in range(len(t) + 1):
                    #if t[i] not in d:
                        #d[t[i]] = 0
                    #else:
                        #d[t[i]] += 1
                #return d
            
            #return anagramDecomp(s) == anagramDecomp(t)

        #if strs == [""]:
            #return [[""]]
        
        #def collectSamples(s: List[str]) -> List[List[str]]:

        res = defaultdict(list) # any missing key automatically 
        # any missing key starts with [] as its value 

        for s in strs:
            count = [0] * 26
            # for each str in strs we initialize a array of 
            # 26 0's each representing one alphabet
            for c in s: 
                count[ord(c) - ord("a")] += 1
            
            res[tuple(count)].append(s)

        return list(res.values())






        