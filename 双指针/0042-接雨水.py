class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1                 # 左右指针从两端出发
        left_max, right_max = 0, 0                       # 左指针走过的最高值、右指针走过的最高值
        ans = 0                                          # 累计总水量
        while left < right:                              # 两个指针相遇前持续处理
            left_max = max(left_max, height[left])       # 先用当前柱子更新左边最高值
            right_max = max(right_max, height[right])    # 先用当前柱子更新右边最高值
            if left_max < right_max:                     # 左边的墙更矮，左指针这根柱子的水位已经能确定
                ans += left_max - height[left]           # 水位就是 left_max
                left += 1                                # 处理完，左指针右移
            else:                                        # 右边的墙更矮（或一样高），右指针这根柱子的水位能确定
                ans += right_max - height[right]         # 水位就是 right_max
                right -= 1                               # 处理完，右指针左移
        return ans                                       # 返回总水量