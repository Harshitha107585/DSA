class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in arr:
            freq[i] = freq.get(i , 0) + 1
        stack = []
        for i , val in freq.items():
            if val == 1:
                stack.append(i)
        if len(stack) >= k:
            return stack[k-1]
        return ""    
        