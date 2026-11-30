
class Solution:  # LeetCode 要求的题解类
    def maxPathSum(self, root: TreeNode | None) -> int:  # Python 3.10+ 写法，等价于 Optional[TreeNode]
        ans = float('-inf')  # 全局答案从 -∞ 开始，保证全是负数时也能取到真实的最大值
        def dfs(node):  # 返回：父节点从 node 这一边最多能获得的好处（没好处就是 0，表示不接）
            nonlocal ans  # 建议放在第一行：ans 要被重新赋值，必须声明为外层变量
            if node is None:  # 空子树
                return 0  # 没有好处
            sum_l = dfs(node.left)  # 左边能提供的好处，已经 >= 0（子节点返回前截断过）
            sum_r = dfs(node.right)  # 右边能提供的好处，同样 >= 0
            ans = max(ans, sum_l + node.val + sum_r)  # 以 node 为最高点的路径：node.val 不截断，保证路径非空
            return max(max(sum_l, sum_r) + node.val, 0)  # 交给父节点前截断：单边和为负就报 0，让父节点别接
        dfs(root)  # 后序遍历整棵树，更新 ans；根的返回值用不到
        return ans  # 返回全局最大值