class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)                               # 数组长度
        answer = [1] * n                            # 先用 answer[i] 存 nums[i] 左边所有数的乘积
        for i in range(1, n):                       # 从左往右递推
            answer[i] = answer[i - 1] * nums[i - 1] # 和解法一的 left 完全一样
        right = 1                                   # right：当前位置右边所有数的乘积，最右边时为空，是 1
        for i in range(n - 1, -1, -1):              # 从右往左，一直到下标 0
            answer[i] *= right                      # 先用：左边乘积 × 右边乘积，得到最终答案
            right *= nums[i]                        # 后更新：把 nums[i] 乘进去，留给左边那个位置用
        return answer                               # 返回结果