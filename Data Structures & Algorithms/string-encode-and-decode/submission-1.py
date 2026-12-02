class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            a=len(i)
            s=s+str(a)+"*"+i
        return s
    def decode(self, s: str) -> List[str]:
        arr=[]
        pointer=0
        n=0
 
        while pointer<len(s):
            de=s.find("*",pointer)
            n=int(s[pointer:de])
            st=de+1
            e=st+n
            arr.append(s[st:e])
            pointer=e
        return arr