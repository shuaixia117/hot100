class Solution:  # LeetCode 要求的题解类
    def isValidBST(self, root: Optional[TreeNode]) -> bool:  # 判断整棵树是否为有效 BST
        stack = []  # LC94 的手动栈：存放"左边还没处理完"的节点
        cur = root  # 下一个要处理的子树的根
        prev = float('-inf')  # 中序序列中上一个访问的值；初始为 -∞，第一个节点一定比它大
        while cur or stack:  # LC94 的循环条件：还有子树要处理，或栈里还有节点
            while cur:  # 一路向左
                stack.append(cur)  # 沿途节点入栈
                cur = cur.left  # 往左走
            cur = stack.pop()  # 弹出：这就是中序序列里的下一个节点
            if cur.val <= prev:  # 【替换 LC94 的 res.append】不严格大于上一个值 → 中序不严格递增
                return False  # 立即判定不是 BST，不用遍历完
            prev = cur.val  # 比较通过后，才把当前值记为"上一个值"
            cur = cur.right  # 转向右子树
        return True  # 整个中序序列都严格递增 → 是 BST