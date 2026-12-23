class Solution:
    def rec(self,i,end,nums,dp):
        if i>=end:
            return 0
        if dp[i]!=-1:
            return dp[i]
        else:
            take=nums[i]+self.rec(i+2,end,nums,dp)
            not_take=self.rec(i+1,end,nums,dp)
            dp[i]=max(take,not_take)
            return dp[i]
        
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]

        dp=[-1]*(n-1)
        dp2=[-1]*n
        rob1=self.rec(0,n-1,nums,dp)
        rob2=self.rec(1,n,nums,dp2)
        return max(rob1,rob2)