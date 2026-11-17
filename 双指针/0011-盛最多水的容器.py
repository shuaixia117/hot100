class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1  # 左右指针分别从两端出发，这时容器宽度最大
        best = 0  # 记录目前找到的最大水量
        while left < right:  # 两个指针相遇前，每一对 (left, right) 都是一个候选容器
            h = min(height[left], height[right])  # 水面高度由较短的那条线决定（短板效应）
            area = h * (right - left)  # 水量 = 高度 × 宽度
            best = max(best, area)  # 用当前容器更新最大值
            if height[left] < height[right]:  # 左边是短板
                left += 1  # 丢掉左边这条线，左指针右移
            else:  # 右边是短板，或者两边一样高
                right -= 1  # 丢掉右边这条线，右指针左移
        return best  # 返回最大水量

