from typing import List  # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行需要写）

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow = 0  # 慢指针：下一个非零数应该放的位置，从0开始
        for fast in range(len(nums)):  # 快指针：从左到右扫描每一个位置
            if nums[fast] != 0:  # 遇到非零才需要处理
                nums[slow], nums[fast] = nums[fast], nums[slow]  # 把这个非零数交换到slow的位置
                slow += 1  # 这个位置放好了，slow指向下一个空位

