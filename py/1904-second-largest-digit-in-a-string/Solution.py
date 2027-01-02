class Solution:
    def secondHighest(self, s: str) -> int:
        res = set()
        for ch in s:
            if ch.isdigit():
                res.add(int(ch))
        res = sorted(res)
        if len(res) > 1:
            return res[-2]
        return -1                  
        
             
        
        