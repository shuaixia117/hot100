from typing import List                    # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行要自己写）


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)                    # 正方形矩阵，行数等于列数，一个 n 就够了

        # ---------- 第一步：转置（沿主对角线翻折） ----------
        for i in range(n):                 # 遍历每一行
            for j in range(i + 1, n):      # 只遍历主对角线右上方的格子，保证每一对只交换一次
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]   # 交换关于对角线对称的两个格子

        # ---------- 第二步：每一行左右反转 ----------
        for row in matrix:                 # row 是对矩阵中某一行的引用
            row.reverse()                  # 原地反转这一行，直接修改矩阵（不 return）