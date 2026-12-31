class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        frnds=list(range(1,n+1))
        ind=0
        while len(frnds)>1:
            ind=(ind+k-1)%len(frnds)
            frnds.pop(ind)
        return frnds[0]