class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for i in range(len(bulbs)):
            freq[bulbs[i]] = freq.get(bulbs[i] , 0 ) + 1
        ans = []    
        for i , val in freq.items():
            if val % 2 == 1:
                ans.append(i)
        ans.sort()
        return ans        