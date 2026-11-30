class Solution:  # LeetCode 要求的题解类
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:  # 返回 BST 中第 k 小的值（k 从 1 开始）
        stack = []  # LC94 的手动栈：存放"左边还没处理完"的节点
        cur = root  # 下一个要处理的子树的根
        while cur or stack:  # LC94 的循环条件
            while cur:  # 一路向左
                stack.append(cur)  # 沿途节点入栈
                cur = cur.left  # 往左走
            cur = stack.pop()  # 弹出：中序序列里的下一个，也就是下一个更大的值
            k -= 1  # 又确定了一个"第几小"，还差 k 个（先减：第 1 次弹出对应第 1 小）
            if k == 0:  # 一个都不差了
                return cur.val  # 当前节点就是第 k 小，立刻返回，后面的节点不再访问
            cur = cur.right  # 还没到，转向右子树继续