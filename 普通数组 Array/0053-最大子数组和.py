class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur = 0                     # cur：以当前元素结尾的最大子数组和；还没开始时是 0
        best = float('-inf')        # best：目前见过的最大子数组和，负无穷保证第一次一定会被更新
        for x in nums:              # 逐个处理每个元素
            cur = max(x, cur + x)   # 要么自己重新开始，要么接在前面那一段后面
            best = max(best, cur)   # 用以 x 结尾的最优值更新全局答案
        return best                 # 返回最大和