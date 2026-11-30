from collections import deque  # 双端队列（LeetCode 一般已预导入，显式写上更保险）

class Solution:  # LeetCode 要求的题解类
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:  # 翻转整棵树，返回根
        if root is None:  # 空树先单独处理，避免把 None 放进队列
            return None  # 空树直接返回
        q = deque([root])  # 待处理节点的队列，从根开始
        while q:  # 还有节点没处理就继续（不需要分层）
            node = q.popleft()  # 取出一个节点
            node.left, node.right = node.right, node.left  # 同时赋值：交换它的左右孩子
            if node.left:  # 交换后的左孩子存在
                q.append(node.left)  # 入队，之后它也要交换自己的孩子
            if node.right:  # 交换后的右孩子存在
                q.append(node.right)  # 入队
        return root  # 所有节点都交换过了，返回根