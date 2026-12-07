class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets=[]
        res=0
        for i in range(len(hamsters)):
            
            if hamsters[i]=='H':
                taken=False
                temp=[]
                if i-1>=0 and hamsters[i-1]=='.':
                    taken=True
                    temp.append(i-1)
                else:
                    temp.append(-1)
                
                if i+1<len(hamsters) and hamsters[i+1]=='.':
                    taken=True
                    temp.append(i+1)
                else:
                    temp.append(-1)
                print(temp)
                buckets.append(temp)
                if not taken:
                    return -1
        i=0
        while(i<len(buckets)):
            if i+1<len(buckets) and buckets[i][-1]==buckets[i+1][0]!=-1:
                i+=1
            res+=1
            i+=1
        return res



        