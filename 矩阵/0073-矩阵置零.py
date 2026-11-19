from typing import List                  # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行要自己写）


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)                  # 行数：外层列表有几个元素就有几行
        n = len(matrix[0])               # 列数：任取一行看长度（题目保证 m、n ≥ 1）
        zero_rows = [False] * m          # zero_rows[i] 为 True：第 i 行原本有 0
        zero_cols = [False] * n          # zero_cols[j] 为 True：第 j 列原本有 0

        for i in range(m):               # 第一遍：逐行遍历
            for j in range(n):           # 逐列遍历
                if matrix[i][j] == 0:    # 发现 0（这一遍不改矩阵，所以看到的 0 一定是原始的）
                    zero_rows[i] = True  # 记下：第 i 行要清零
                    zero_cols[j] = True  # 记下：第 j 列要清零

        for i in range(m):               # 第二遍：再次逐行遍历
            for j in range(n):           # 逐列遍历
                if zero_rows[i] or zero_cols[j]:  # 所在行或所在列被标记过
                    matrix[i][j] = 0     # 直接改原矩阵，不需要 return