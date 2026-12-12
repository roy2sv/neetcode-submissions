class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a={}
        b={}
        if (len(s) !=len(t)):
            return False
        for i,j in zip(s,t):
            if i in a:
                a[i]+=1
            else:
                a[i]=1
            if j in b:
                 b[j]+=1
            else:
                b[j]=1
        
        if a==b:
            print(a,b)
            return True
        else:
            return False
        