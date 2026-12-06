class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        ans = 1
        for i in range(n):
            if i < k:
                ans = ans * 26
            else:
                ans = ans * 25
            ans = ans % mod    
        return ans        
        