class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_len=0
        i=0
        if len(nums)>1:
            while i<len(nums):
                if nums[i]==0:
                    i+=1
                    continue
                max_len=max(max_len,1)
                j=i+1
                while j<len(nums):
                    if nums[j]==1:
                        max_len=max(max_len,j-i+1)
                        j+=1
                    else:
                        break
                i=j

            return max_len
        else:
            if nums[0]==1:
                return 1
            else:
                return 0

        

        