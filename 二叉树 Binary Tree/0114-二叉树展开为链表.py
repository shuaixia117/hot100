class Solution:  # LeetCode 要求的题解类
    def flatten(self, root: Optional[TreeNode]) -> None:  # 原地修改，不返回任何值
        cur = root  # cur 沿着最终链表的方向（right）一路往下走
        while cur:  # 还没走到链表末尾
            if cur.left:  # 有左子树，才需要搬动
                pre = cur.left  # 从左孩子出发
                while pre.right:  # 沿右指针一直走到底
                    pre = pre.right  # 找到左子树里"最右"的节点
                pre.right = cur.right  # ① 原来的右子树接到 pre 后面（必须先做，否则 cur.right 会被覆盖丢失）
                cur.right = cur.left  # ② 左子树整体搬到右边
                cur.left = None  # ③ 左边清空
            cur = cur.right  # 处理链上的下一个节点（可能是刚搬过来的左子树的根）