#LC 187 : REPEATED DNA SUBSTRING 

class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        if len(s)<10:
            return []
        freq = {}
        l = 0
        r = 9 
        while l<r and r<len(s):
            freq[s[l:r+1]] = freq.get(s[l:r+1],0) + 1
            l+=1 
            r+=1 
        return list(set(s for s , count in freq.items() if count>1))