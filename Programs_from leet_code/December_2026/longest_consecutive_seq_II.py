from typing import List
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        k=set(nums)
        nums=list(k)
        l=[]
        for i in nums:
            if i-1 not in k:
                l.append(i)
        countmax=0
        count=1
        for j in l:
            count=1
            current=j
            while current+1 in k:
                current+=1
                count+=1
            if countmax<count:
                countmax=count
        return countmax