class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)                  # 数组长度
        k %= n                         # 轮转 n 次等于没转，只保留余数

        def reverse(left: int, right: int) -> None:  # 原地翻转 nums[left..right]，两端都包含
            while left < right:        # 两个指针相遇前持续交换
                nums[left], nums[right] = nums[right], nums[left]  # 交换两端
                left += 1              # 左指针右移
                right -= 1             # 右指针左移

        reverse(0, n - 1)              # 第一步：整体翻转
        reverse(0, k - 1)              # 第二步：翻转前 k 个
        reverse(k, n - 1)              # 第三步：翻转剩下的 n−k 个


##最简单的方式/在不要求O（1）空间的情况下：
# k %= len(nums)
# nums[:] = nums[-k:] + nums[:-k]