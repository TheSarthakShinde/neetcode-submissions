class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        posidx = 0
        negidx = 1
        ans= [0] * len(nums)
        for num in nums:
            if num < 0:
                ans[negidx] = num
                negidx += 2
            else:
                ans[posidx] = num
                posidx += 2
        return ans
        