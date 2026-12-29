class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        l = len(nums)
        digsum = 0
        for i in range(len(nums)):
            isGood = True
            if i-k >= 0 and nums[i-k] >= nums[i]:
                isGood=False
            if i+k < l and nums[i+k] >= nums[i]:
                isGood = False
            if isGood:
                digsum+=nums[i]
        return digsum
            
            


        return digsum

        