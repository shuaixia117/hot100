class Solution:  # LeetCode 要求的题解类
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:  # 返回整棵树的直径（边数）
        ans = 0  # 全局答案：目前见过的"以某节点为最高点的最长路径"的最大边数
        def depth(node):  # 返回以 node 为根的子树的最大深度（节点数），顺便更新 ans
            nonlocal ans  # 声明 ans 是外层变量，因为下面要对它重新赋值
            if node is None:  # 递归出口：空树
                return 0  # 空树深度为 0
            left_depth = depth(node.left)  # 左子树最大深度 L（同时左子树内部所有节点都已更新过 ans）
            right_depth = depth(node.right)  # 右子树最大深度 R（同时右子树内部所有节点都已更新过 ans）
            ans = max(ans, left_depth + right_depth)  # 以 node 为最高点、左右都用上的路径有 L+R 条边，用它更新答案
            return max(left_depth, right_depth) + 1  # 汇报给父节点：只能选更深的一边，再加上 node 自己
        depth(root)  # 从根开始递归；返回值是整棵树的深度，这里用不到
        return ans  # 返回直径（不是 depth(root) 的返回值！）