class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)                                          # 数组长度
        for i in range(n):                                     # 逐个检查每个位置
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:  # 这个数有座位，且座位上还不是它
                j = nums[i] - 1                                # 先算出它应该去的座位下标
                nums[i], nums[j] = nums[j], nums[i]            # 送它回座位，把座位上原来的数换到 i 来
        for i in range(n):                                     # 再从头检查每个座位
            if nums[i] != i + 1:                               # 第 i 个座位应该坐 i+1，没坐对
                return i + 1                                   # i+1 就是缺失的第一个正数
        return n + 1                                           # 1 到 n 都在，答案是 n+1