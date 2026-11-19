from typing import List                        # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行要自己写）


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])     # 行数、列数
        i, j = 0, n - 1                        # 从右上角出发：第 0 行、最后一列

        while i < m and j >= 0:                # 剩余的子矩阵还不为空（行没走出下边界，列没走出左边界）
            x = matrix[i][j]                   # 当前格子的值，存进 x 避免重复写下标
            if x == target:                    # 找到目标
                return True                    # 直接返回，函数结束
            elif x > target:                   # 当前值太大：第 j 列从这里往下都 ≥ x，不可能有 target
                j -= 1                         # 排除这一列，往左移
            else:                              # 当前值太小：第 i 行从这里往左都 ≤ x，不可能有 target
                i += 1                         # 排除这一行，往下移

        return False                           # 走出矩阵还没找到，说明不存在