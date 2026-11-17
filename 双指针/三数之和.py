class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []                                         # 存放所有满足条件且不重复的三元组
        nums.sort()                                      # 先排序：双指针能用、重复元素会挨在一起
        n = len(nums)                                    # 数组长度
        for i in range(n - 2):                           # 固定第一个数 nums[i]，后面至少要留两个位置给 left 和 right
            if nums[i] > 0:                              # 排序后最小的数都大于 0，三数之和不可能为 0
                break                                    # 后面的 i 只会更大，直接结束
            if i > 0 and nums[i] == nums[i - 1]:         # 和上一个 i 的值相同，以它开头的三元组已经找过了
                continue                                 # 跳过，避免重复
            left, right = i + 1, n - 1                   # 在 i 右边的区间里用双指针找另外两个数
            while left < right:                          # 两个指针相遇前持续查找
                total = nums[i] + nums[left] + nums[right]  # 当前三个数的和
                if total < 0:                            # 和太小
                    left += 1                            # 左指针右移，换一个更大的数
                elif total > 0:                          # 和太大
                    right -= 1                           # 右指针左移，换一个更小的数
                else:                                    # 和正好为 0
                    res.append([nums[i], nums[left], nums[right]])  # 记录这个三元组
                    while left < right and nums[left] == nums[left + 1]:    # 跳过和当前 left 值相同的元素
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:  # 跳过和当前 right 值相同的元素
                        right -= 1
                    left += 1                            # 两个指针都再走一步，离开刚用过的值
                    right -= 1
        return res                                       # 返回结果，注意缩进在 for 循环外面