class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r=0,len(numbers)-1
        res=[]
        for i in range (len(numbers)):
            if (numbers[l]+ numbers[r]) > target:
                r=r-1
            elif (numbers[l]+ numbers[r]) < target:
                l=l+1
            else:
                res.append(l+1)
                res.append(r+1)
                return res

        