class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        total = 0
        for num in nums:
            freq = {}
            for digit in str(num):
                freq[digit] = freq.get(digit , 0 )+1
            for digit , count in freq.items():
                if count >= 2:
                    total += int(digit) * count
        return total            
                
            
         