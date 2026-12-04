class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d={}
        a={}
        l=0
        for i in s1:
            a[i]=a.get(i,0)+1
        print(a)
        for r in range(len(s2)):
            d[s2[r]]=d.get(s2[r],0)+1
            while r-l+1>len(s1):
                d[s2[l]]-=1
                l+=1
            t=True
            for i in a:
                if d.get(i,0)!=a[i]:
                    t=False
                    break
            if t:
                print(r,l)
                return True
        return False

