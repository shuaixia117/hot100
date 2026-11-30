from collections import defaultdict  # 访问不存在的键时自动给默认值的字典

class Solution:  # LeetCode 要求的题解类
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:  # 返回和为 targetSum 的向下路径条数
        cnt = defaultdict(int)  # 前缀和 → 在"当前根到节点路径"上出现的次数（不存在的键默认为 0）
        cnt[0] = 1  # 空前缀：让"从根开始"的路径也能被统计到（LC560 同款初始化）
        def dfs(node, cur):  # cur 是从根到 node 父节点为止的前缀和；返回以 node 子树中各节点为终点的路径总数
            if node is None:  # 空节点
                return 0  # 没有路径
            cur += node.val  # 加上自己：现在 cur 是从根到 node 的前缀和
            res = cnt[cur - targetSum]  # 先查：有几个祖先前缀和等于 cur - target，就有几条以 node 为终点的路径
            cnt[cur] += 1  # 后加：把自己的前缀和放进表，供子孙查询
            res += dfs(node.left, cur)  # 左子树里的路径数
            res += dfs(node.right, cur)  # 右子树里的路径数
            cnt[cur] -= 1  # 回溯：离开 node，撤销它的前缀和，不能让兄弟子树看到
            return res  # 返回这棵子树内的路径总数
        return dfs(root, 0)  # 从根开始，根之前的前缀和为 0