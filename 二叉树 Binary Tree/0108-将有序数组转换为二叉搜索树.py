class Solution:  # LeetCode 要求的题解类
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:  # 输入升序数组，返回平衡 BST 的根
        def build(lo, hi):  # 用 nums[lo..hi]（闭区间，两端都包含）构建平衡 BST，返回其根
            if lo > hi:  # 闭区间下 lo > hi 表示空区间（lo == hi 时还剩一个元素，不能当空）
                return None  # 没有元素，返回空树
            mid = (lo + hi) // 2  # 中间位置（// 是整除）；长度为偶数时取左边那个中间
            root = TreeNode(nums[mid])  # 中间元素当根：保证左右两边元素个数最多差 1
            root.left = build(lo, mid - 1)  # 左半段 [lo, mid-1]：都比根小，构建左子树
            root.right = build(mid + 1, hi)  # 右半段 [mid+1, hi]：都比根大，构建右子树
            return root  # 返回这一段构建出的子树的根
        return build(0, len(nums) - 1)  # 闭区间：最后一个下标是 len(nums)-1