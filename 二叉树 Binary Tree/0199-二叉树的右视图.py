from collections import deque  # 双端队列（LeetCode 一般已预导入，显式写上更保险）

class Solution:  # LeetCode 要求的题解类
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:  # 返回从右侧看到的节点值，从上到下
        if root is None:  # 空树
            return []  # 什么都看不到
        res = []  # 结果：每层一个值
        queue = deque([root])  # 队列初始只有根
        while queue:  # 还有层没处理
            size = len(queue)  # 本层节点数：必须先存下来，因为循环中队列长度会不断变化
            for i in range(size):  # i 是本层的第几个节点（从左到右，从 0 开始）
                node = queue.popleft()  # 取出本层的第 i 个节点
                if i == size - 1:  # 本层最后一个 = 本层最右边的节点
                    res.append(node.val)  # 从右侧能看到它
                if node.left:  # 有左孩子
                    queue.append(node.left)  # 入队（属于下一层）
                if node.right:  # 有右孩子
                    queue.append(node.right)  # 入队（属于下一层）
        return res  # 返回右视图