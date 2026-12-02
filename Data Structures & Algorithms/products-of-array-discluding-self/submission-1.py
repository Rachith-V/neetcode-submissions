class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr=[]
        '''
        i=0
        while i<len(nums):
            m=1
            for j in range(len(nums)):
                if i!=j:
                    m*=nums[j]
            arr.append(m)
            i+=1
        return arr
        '''
        prefix=[1]*len(nums)
        suffix=[1]*len(nums)
        for i in range(1,len(nums)):
            prefix[i]=prefix[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            suffix[i]=suffix[i+1]*nums[i+1]
        for i in range(len(nums)):
            arr.append(prefix[i]*suffix[i])
        return arr