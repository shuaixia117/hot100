from collections import deque  # 双端队列（LeetCode 一般已预导入，显式写上更保险）

class Solution:  # LeetCode 要求的题解类
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:  # 返回嵌套列表，每个子列表是一层
        if root is None:  # 空树：一层都没有
            return []  # 返回空列表（不是 [[]]）
        res = []  # 最终结果，每个元素是一层的值列表
        queue = deque([root])  # 队列初始只有根，代表第 0 层
        while queue:  # 队列不空，说明还有一层没处理
            level = []  # 【加①】新的一层：让 level 指向一个全新的空列表
            for _ in range(len(queue)):  # len(queue) 在循环开始时只算一次 = 本层节点数
                node = queue.popleft()  # 取出本层的一个节点（从左到右）
                level.append(node.val)  # 【加②】把它的值放进本层列表
                if node.left:  # 有左孩子
                    queue.append(node.left)  # 左孩子属于下一层，排到队尾
                if node.right:  # 有右孩子
                    queue.append(node.right)  # 右孩子属于下一层，排到队尾
            res.append(level)  # 【加③】本层处理完，把整层放进结果
        return res  # 返回所有层

    ### 方法二DFS
    class Solution:  # LeetCode 要求的题解类
        def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:  # 返回嵌套列表，每个子列表是一层
            res = []  # 结果：res[d] 存第 d 层的值

            def dfs(node, depth):  # 前序遍历：node 是当前节点，depth 是它所在的层号（根为 0）
                if node is None:  # 空节点
                    return  # 直接返回
                if depth == len(res):  # 第一次来到这一层（res 里还没有第 depth 层）
                    res.append([])  # 为这一层新建一个空列表
                res[depth].append(node.val)  # 把当前节点值放进它所在的那一层
                dfs(node.left, depth + 1)  # 先左：保证同一层里左边的节点先被放进去
                dfs(node.right, depth + 1)  # 再右

            dfs(root, 0)  # 根节点在第 0 层（层号从 0 开始，正好对应列表下标）
            return res  # 空树时 dfs 直接返回，res 保持 []