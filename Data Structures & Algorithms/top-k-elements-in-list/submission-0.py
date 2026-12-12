class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s={}
        for i in nums:
            if i in s:
                s[i]+=1
            else:
                s[i]=0
        s={k:v for k,v in sorted(s.items(), key=lambda item:item[1],reverse=True)}
        b=[]
        for a in s.items():
            b.append(a[0])
            k-=1
            if k==0:
                break
        return b