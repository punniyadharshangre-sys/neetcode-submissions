class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        ans=[]
        if len(nums)>0:
            if nums[0]>lower:
                ans.append([lower,nums[0]-1])
            i=0
            while i<len(nums)-1:
                if nums[i]+1!=nums[i+1]:
                    ans.append([nums[i]+1,nums[i+1]-1])
                i+=1
            if nums[i]<upper:
                ans.append([nums[i]+1,upper])
        else:
            ans.append([lower,upper])
        
        return ans







        