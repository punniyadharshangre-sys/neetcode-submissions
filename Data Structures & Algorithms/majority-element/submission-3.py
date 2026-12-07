class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        if len(nums)>1:
            length=len(nums)//2
            hash_map={}
            for n in nums:
                if n in hash_map:
                    hash_map[n]+=1
                    if hash_map[n]>length:
                        return n
                else:
                    hash_map[n]=1
        else:
            return nums[0]

        