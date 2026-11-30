class Solution:  # LeetCode 要求的题解类
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':  # 返回在 root 子树中找到的 p/q，或它们的 LCA
        if root is None or root is p or root is q:  # 空树，或者自己就是 p 或 q
            return root  # 空树返回 None；是 p/q 就返回自己，不必再往下找（见前置知识 4）
        left = self.lowestCommonAncestor(root.left, p, q)  # 在左子树里找：结果是 None、p、q 或 LCA
        right = self.lowestCommonAncestor(root.right, p, q)  # 在右子树里找
        if left and right:  # 两边都找到了：p、q 分居两侧
            return root  # 当前节点是第一个汇合点，就是 LCA
        return left if left else right  # 只有一边有结果（或都没有）：把有结果的那边往上传（都没有时返回 None）