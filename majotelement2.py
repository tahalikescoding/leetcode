#LC 229 : MAJORITY ELEMET 2 

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num,0)+1
            if len(freq) == 3:
                for key in list(freq.keys()):
                    freq[key] = freq.get(key)-1
                    if freq[key] == 0:
                        freq.pop(key) 
        if not freq:
            return []
        return [num for num in freq.keys() if nums.count(num)>len(nums)//3]