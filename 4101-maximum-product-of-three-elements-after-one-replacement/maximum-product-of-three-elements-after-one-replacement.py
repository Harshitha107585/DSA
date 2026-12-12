class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        a = nums[0] * nums[1] * 100000
        b = nums[-1] * nums[-2] * 100000
        c = nums[0] * nums[-1] * -100000
        return max(a,b,c)

        


        

