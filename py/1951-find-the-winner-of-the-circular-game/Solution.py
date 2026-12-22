class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        total = list(range(1,n+1))
        i = 0
        while len(total) > 1:
            i = (i+k-1) % len(total) 
            total.pop(i)
            
        return total[0]    
        
        
            

             
        