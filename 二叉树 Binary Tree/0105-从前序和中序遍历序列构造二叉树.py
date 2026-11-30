class Solution:  # LeetCode 要求的题解类
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:  # 用前序和中序重建树，返回根
        index = {val: i for i, val in enumerate(inorder)}  # 值 → 中序下标
        pre_idx = 0  # 前序指针：下一个要被用作根的前序元素的下标
        def build(in_lo, in_hi):  # 用中序区间 [in_lo, in_hi]（闭区间）对应的那些节点构造子树
            nonlocal pre_idx  # pre_idx 要被重新赋值（+= 1），必须声明
            if in_lo > in_hi:  # 中序区间为空：这棵子树没有节点
                return None  # 空树（不消耗前序元素）
            root_val = preorder[pre_idx]  # 按前序顺序取下一个元素，它就是当前子树的根
            pre_idx += 1  # 这个元素已用掉，指针后移
            root = TreeNode(root_val)  # 创建根节点
            k = index[root_val]  # 根在中序中的位置
            root.left = build(in_lo, k - 1)  # 必须先建左子树：前序里根后面紧跟的是整个左子树
            root.right = build(k + 1, in_hi)  # 左子树把它的元素全部消耗完后，指针正好指向右子树的根
            return root  # 返回这棵子树的根
        return build(0, len(inorder) - 1)  # 从完整的中序区间开始