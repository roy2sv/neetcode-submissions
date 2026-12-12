class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        a=[]
        nums.sort()
        r=len(nums)-1
        for i in range(len(nums)-2):
            if (nums[i]==nums[i-1] and i >0) :
                continue
            self.getpairs((i+1),r,-nums[i],nums,a)
        return a

    def getpairs(self,l,r,target,nums,a):
        while l <r:
            if nums[l]+nums[r] > target:
                r=r-1
            elif nums[l]+nums[r]< target:
                l=l+1
            else:
                a.append([nums[l],nums[r],-target])
                l+=1
                r-=1
                while l < r and nums[l] == nums[l-1]:
                    l += 1
                while l < r and nums[r] == nums[r+1]:
                    r -= 1