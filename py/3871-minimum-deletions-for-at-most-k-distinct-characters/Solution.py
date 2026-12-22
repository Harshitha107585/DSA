class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for i in range(len(s)):
            freq[s[i]] = freq.get(s[i] , 0 ) + 1
        freq = sorted(freq.values() , reverse = True)

        return sum(freq[k:])

        

        