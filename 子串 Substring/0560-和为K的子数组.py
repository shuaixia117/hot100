from collections import defaultdict  # 访问不存在的 key 时自动给默认值

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        count = defaultdict(int)      # 哈希表：前缀和 → 这个前缀和出现过几次
        count[0] = 1                  # 空前缀（一个数都没加）的和是 0，先登记 1 次
        pre = 0                       # 当前前缀和：从 nums[0] 加到当前元素
        ans = 0                       # 和为 k 的子数组个数
        for x in nums:                # 逐个加入元素
            pre += x                  # 更新前缀和
            ans += count[pre - k]     # 前面有几个前缀和等于 pre-k，就有几段以 x 结尾、和为 k 的子数组
            count[pre] += 1           # 把当前前缀和登记进去，留给后面的元素来查
        return ans                    # 返回总个数