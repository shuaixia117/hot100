from typing import List                              # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行要自己写）


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []                                  # 按螺旋顺序存放取出的元素
        top, bottom = 0, len(matrix) - 1             # 上下边界：未访问区域的第一行和最后一行（闭区间）
        left, right = 0, len(matrix[0]) - 1          # 左右边界：未访问区域的第一列和最后一列（闭区间）

        while top <= bottom and left <= right:       # 只要未访问的矩形还不为空，就继续走一圈
            for j in range(left, right + 1):         # ① 上边：在第 top 行，从左走到右
                result.append(matrix[top][j])        # 取出元素
            top += 1                                 # 上边这一行用完了，上边界下移

            for i in range(top, bottom + 1):         # ② 右边：在第 right 列，从上走到下
                result.append(matrix[i][right])      # 取出元素
            right -= 1                               # 右边这一列用完了，右边界左移

            if top <= bottom:                        # 还有没走过的行，才走下边（防止单行时走回头路）
                for j in range(right, left - 1, -1): # ③ 下边：在第 bottom 行，从右走到左
                    result.append(matrix[bottom][j]) # 取出元素
                bottom -= 1                          # 下边这一行用完了，下边界上移

            if left <= right:                        # 还有没走过的列，才走左边（防止单列时走回头路）
                for i in range(bottom, top - 1, -1): # ④ 左边：在第 left 列，从下走到上
                    result.append(matrix[i][left])   # 取出元素
                left += 1                            # 左边这一列用完了，左边界右移

        return result                                # 返回螺旋顺序的结果