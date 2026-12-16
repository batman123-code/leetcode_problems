class Solution:
    def rec(self,i,nums,dp):
        if i>=len(nums):
            return 0
        if dp[i]!=-1:
            return dp[i]
        else:
            take=nums[i]+self.rec(i+2,nums,dp)
            not_take=self.rec(i+1,nums,dp)
            dp[i]=max(take,not_take)
            return dp[i]
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        dp=[-1]*(n)
        return self.rec(0,nums,dp)