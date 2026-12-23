class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        res = []
        stack = []
        j = 0
        for i in range(1 , n+1):
            stack.append(i)
            res.append("Push")
            
            if i == target[j]:
                j+=1
            else:
                stack.pop()
                res.append("Pop")   
            if j == len(target):
                break
        return res             

