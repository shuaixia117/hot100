#递归
class Solution:  # LeetCode 要求的题解类
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:  # 判断整棵树是否轴对称
        def is_mirror(a, b):  # 判断以 a 为根的树和以 b 为根的树是否互为镜像
            if a is None and b is None:  # 情况1：两边都空
                return True  # 对得上，镜像成立
            if a is None or b is None:  # 情况2：走到这里说明不是两个都空，那就是恰好一个空
                return False  # 一边有一边没有，结构不对称
            if a.val != b.val:  # 情况3：两个都非空，才能安全地比较值
                return False  # 值不同，不对称
            return is_mirror(a.left, b.right) and is_mirror(a.right, b.left)  # 外侧配外侧、内侧配内侧，都成立才算镜像（短路：外侧失败就不比内侧）
        if root is None:  # 题目保证至少 1 个节点，这里只是防御性处理
            return True  # 空树视为对称
        return is_mirror(root.left, root.right)  # 整棵树对称 ⟺ 根的左右子树互为镜像

#迭代
from collections import deque  # 双端队列（LeetCode 一般已预导入，显式写上更保险）

class Solution:  # LeetCode 要求的题解类
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:  # 判断整棵树是否轴对称
        if root is None:  # 防御性处理：空树
            return True  # 空树视为对称
        queue = deque([(root.left, root.right)])  # 队列里每个元素是一对"需要互为镜像"的节点，初始为根的左右孩子
        while queue:  # 还有节点对没检查
            a, b = queue.popleft()  # 取出一对，用元组拆包分别赋给 a 和 b
            if a is None and b is None:  # 两个都空：这一对没问题
                continue  # 跳过这一对，继续检查队列里的下一对（不能直接 return True）
            if a is None or b is None:  # 恰好一个空
                return False  # 结构不对称，直接得出结论
            if a.val != b.val:  # 两个都非空但值不同
                return False  # 不对称
            queue.append((a.left, b.right))  # 外侧配外侧，作为新的一对入队
            queue.append((a.right, b.left))  # 内侧配内侧，作为新的一对入队
        return True  # 所有节点对都检查完且没出问题 → 对称