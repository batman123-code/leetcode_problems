class Solution:
    def rec(self,i,sum1,total,nums,dp):
        if sum1>total//2:
            return False
        if sum1==total//2:
            return True
        if i==len(nums):
            return False
        if dp[i][sum1]!=-1:
            return d[i][sum1]
        else:
            take=self.rec(i+1,sum1+nums[i],total,nums,dp)
            not_take=self.rec(i+1,sum1,total,nums,dp)
            dp[i][sum1]=(take or not_take)
            return dp[i][sum1]
    def canPartition(self, nums: list[int]) -> bool:
        n=len(nums)
        total=sum(nums)
        if n==1:
            return False
        if total%2!=0:
            return False
        dp=[[-1 for j in range(total//2+1)]for j in range(n)]
        return self.rec(0,0,total,nums,dp)