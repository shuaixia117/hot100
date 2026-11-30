# LeetCode Hot 100

我自己的 [LeetCode Hot 100](https://leetcode.cn/studyplan/top-100-liked/) 练习记录：Python 题解 + HTML 动画（便于理解思路）。

## 目录约定

每道题的代码和动画放在对应的分类文件夹里。文件夹统一命名为 `中文 英文`，文件名统一为 `四位题号-题名`：

```
双指针 Two Pointers/
  0042-接雨水.py      ← 题解
  0042-接雨水.html    ← 动画（下载到本地用浏览器打开）
```

17 个分类的文件夹名（还没开始的分类，新建文件夹时照着起名）：

| | | | |
|---|---|---|---|
| 哈希 Hash | 双指针 Two Pointers | 滑动窗口 Sliding Window | 子串 Substring |
| 普通数组 Array | 矩阵 Matrix | 链表 Linked List | 二叉树 Binary Tree |
| 图论 Graph | 回溯 Backtracking | 二分查找 Binary Search | 栈 Stack |
| 堆 Heap | 贪心算法 Greedy | 动态规划 Dynamic Programming | 多维动态规划 Multidimensional DP |
| 技巧 Tricks | | | |

## 更新进度

下面的进度表由脚本自动生成，**不要手动改**（标记之外的内容可以随便改）：

```bash
python3 update_readme.py
```

也可以让每次 `git commit` 自动更新（每台电脑只需运行一次）：

```bash
git config core.hooksPath .githooks
```

<!-- PROGRESS:START -->
## 总进度

`██████████░░░░░░░░░░` **50 / 100**（50%）　·　🎬 动画 50 个

| 分类 | 已完成 | 动画 |
|---|:-:|:-:|
| [哈希 Hash](#哈希-hash) | 3 / 3 ✅ | 3 |
| [双指针 Two Pointers](#双指针-two-pointers) | 4 / 4 ✅ | 4 |
| [滑动窗口 Sliding Window](#滑动窗口-sliding-window) | 2 / 2 ✅ | 2 |
| [子串 Substring](#子串-substring) | 3 / 3 ✅ | 3 |
| [普通数组 Array](#普通数组-array) | 5 / 5 ✅ | 5 |
| [矩阵 Matrix](#矩阵-matrix) | 4 / 4 ✅ | 4 |
| [链表 Linked List](#链表-linked-list) | 14 / 14 ✅ | 14 |
| [二叉树 Binary Tree](#二叉树-binary-tree) | 15 / 15 ✅ | 15 |
| [图论 Graph](#图论-graph) | 0 / 4 |  |
| [回溯 Backtracking](#回溯-backtracking) | 0 / 8 |  |
| [二分查找 Binary Search](#二分查找-binary-search) | 0 / 6 |  |
| [栈 Stack](#栈-stack) | 0 / 5 |  |
| [堆 Heap](#堆-heap) | 0 / 3 |  |
| [贪心算法 Greedy](#贪心算法-greedy) | 0 / 4 |  |
| [动态规划 Dynamic Programming](#动态规划-dynamic-programming) | 0 / 10 |  |
| [多维动态规划 Multidimensional DP](#多维动态规划-multidimensional-dp) | 0 / 5 |  |
| [技巧 Tricks](#技巧-tricks) | 0 / 5 |  |
| **合计** | **50 / 100** | **50** |

## 哈希 Hash

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 1 | [两数之和](https://leetcode.cn/problems/two-sum/) | 🟢 简单 | [py](<哈希 Hash/0001-两数之和.py>) | [🎬](<哈希 Hash/0001-两数之和.html>) |
| ✅ | 49 | [字母异位词分组](https://leetcode.cn/problems/group-anagrams/) | 🟡 中等 | [py](<哈希 Hash/0049-字母异位词分组.py>) | [🎬](<哈希 Hash/0049-字母异位词分组.html>) |
| ✅ | 128 | [最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/) | 🟡 中等 | [py](<哈希 Hash/0128-最长连续序列.py>) | [🎬](<哈希 Hash/0128-最长连续序列.html>) |

## 双指针 Two Pointers

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 283 | [移动零](https://leetcode.cn/problems/move-zeroes/) | 🟢 简单 | [py](<双指针 Two Pointers/0283-移动零.py>) | [🎬](<双指针 Two Pointers/0283-移动零.html>) |
| ✅ | 11 | [盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/) | 🟡 中等 | [py](<双指针 Two Pointers/0011-盛最多水的容器.py>) | [🎬](<双指针 Two Pointers/0011-盛最多水的容器.html>) |
| ✅ | 15 | [三数之和](https://leetcode.cn/problems/3sum/) | 🟡 中等 | [py](<双指针 Two Pointers/0015-三数之和.py>) | [🎬](<双指针 Two Pointers/0015-三数之和.html>) |
| ✅ | 42 | [接雨水](https://leetcode.cn/problems/trapping-rain-water/) | 🔴 困难 | [py](<双指针 Two Pointers/0042-接雨水.py>) | [🎬](<双指针 Two Pointers/0042-接雨水.html>) |

## 滑动窗口 Sliding Window

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 3 | [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | 🟡 中等 | [py](<滑动窗口 Sliding Window/0003-无重复字符的最长子串.py>) | [🎬](<滑动窗口 Sliding Window/0003-无重复字符的最长子串.html>) |
| ✅ | 438 | [找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | 🟡 中等 | [py](<滑动窗口 Sliding Window/0438-找到字符串中所有字母异位词.py>) | [🎬](<滑动窗口 Sliding Window/0438-找到字符串中所有字母异位词.html>) |

## 子串 Substring

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 560 | [和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) | 🟡 中等 | [py](<子串 Substring/0560-和为K的子数组.py>) | [🎬](<子串 Substring/0560-和为K的子数组.html>) |
| ✅ | 239 | [滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) | 🔴 困难 | [py](<子串 Substring/0239-滑动窗口最大值.py>) | [🎬](<子串 Substring/0239-滑动窗口最大值.html>) |
| ✅ | 76 | [最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/) | 🔴 困难 | [py](<子串 Substring/0076-最小覆盖子串.py>) | [🎬](<子串 Substring/0076-最小覆盖子串.html>) |

## 普通数组 Array

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 53 | [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) | 🟡 中等 | [py](<普通数组 Array/0053-最大子数组和.py>) | [🎬](<普通数组 Array/0053-最大子数组和.html>) |
| ✅ | 56 | [合并区间](https://leetcode.cn/problems/merge-intervals/) | 🟡 中等 | [py](<普通数组 Array/0056-合并区间.py>) | [🎬](<普通数组 Array/0056-合并区间.html>) |
| ✅ | 189 | [轮转数组](https://leetcode.cn/problems/rotate-array/) | 🟡 中等 | [py](<普通数组 Array/0189-轮转数组.py>) | [🎬](<普通数组 Array/0189-轮转数组.html>) |
| ✅ | 238 | [除自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) | 🟡 中等 | [py](<普通数组 Array/0238-除自身以外数组的乘积.py>) | [🎬](<普通数组 Array/0238-除自身以外数组的乘积.html>) |
| ✅ | 41 | [缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) | 🔴 困难 | [py](<普通数组 Array/0041-缺失的第一个正数.py>) | [🎬](<普通数组 Array/0041-缺失的第一个正数.html>) |

## 矩阵 Matrix

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 73 | [矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes/) | 🟡 中等 | [py](<矩阵 Matrix/0073-矩阵置零.py>) | [🎬](<矩阵 Matrix/0073-矩阵置零.html>) |
| ✅ | 54 | [螺旋矩阵](https://leetcode.cn/problems/spiral-matrix/) | 🟡 中等 | [py](<矩阵 Matrix/0054-螺旋矩阵.py>) | [🎬](<矩阵 Matrix/0054-螺旋矩阵.html>) |
| ✅ | 48 | [旋转图像](https://leetcode.cn/problems/rotate-image/) | 🟡 中等 | [py](<矩阵 Matrix/0048-旋转图像.py>) | [🎬](<矩阵 Matrix/0048-旋转图像.html>) |
| ✅ | 240 | [搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/) | 🟡 中等 | [py](<矩阵 Matrix/0240-搜索二维矩阵II.py>) | [🎬](<矩阵 Matrix/0240-搜索二维矩阵II.html>) |

## 链表 Linked List

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 160 | [相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists/) | 🟢 简单 | [py](<链表 Linked List/0160-相交链表.py>) | [🎬](<链表 Linked List/0160-相交链表.html>) |
| ✅ | 206 | [反转链表](https://leetcode.cn/problems/reverse-linked-list/) | 🟢 简单 | [py](<链表 Linked List/0206-反转链表.py>) | [🎬](<链表 Linked List/0206-反转链表.html>) |
| ✅ | 234 | [回文链表](https://leetcode.cn/problems/palindrome-linked-list/) | 🟢 简单 | [py](<链表 Linked List/0234-回文链表.py>) | [🎬](<链表 Linked List/0234-回文链表.html>) |
| ✅ | 141 | [环形链表](https://leetcode.cn/problems/linked-list-cycle/) | 🟢 简单 | [py](<链表 Linked List/0141-环形链表.py>) | [🎬](<链表 Linked List/0141-环形链表.html>) |
| ✅ | 142 | [环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/) | 🟡 中等 | [py](<链表 Linked List/0142-环形链表II.py>) | [🎬](<链表 Linked List/0142-环形链表II.html>) |
| ✅ | 21 | [合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists/) | 🟢 简单 | [py](<链表 Linked List/0021-合并两个有序链表.py>) | [🎬](<链表 Linked List/0021-合并两个有序链表.html>) |
| ✅ | 2 | [两数相加](https://leetcode.cn/problems/add-two-numbers/) | 🟡 中等 | [py](<链表 Linked List/0002-两数相加.py>) | [🎬](<链表 Linked List/0002-两数相加.html>) |
| ✅ | 19 | [删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | 🟡 中等 | [py](<链表 Linked List/0019-删除链表的倒数第N个结点.py>) | [🎬](<链表 Linked List/0019-删除链表的倒数第N个结点.html>) |
| ✅ | 24 | [两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) | 🟡 中等 | [py](<链表 Linked List/0024-两两交换链表中的节点.py>) | [🎬](<链表 Linked List/0024-两两交换链表中的节点.html>) |
| ✅ | 25 | [K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/) | 🔴 困难 | [py](<链表 Linked List/0025-K个一组翻转链表.py>) | [🎬](<链表 Linked List/0025-K个一组翻转链表.html>) |
| ✅ | 138 | [随机链表的复制](https://leetcode.cn/problems/copy-list-with-random-pointer/) | 🟡 中等 | [py](<链表 Linked List/0138-随机链表的复制.py>) | [🎬](<链表 Linked List/0138-随机链表的复制.html>) |
| ✅ | 148 | [排序链表](https://leetcode.cn/problems/sort-list/) | 🟡 中等 | [py](<链表 Linked List/0148-排序链表.py>) | [🎬](<链表 Linked List/0148-排序链表.html>) |
| ✅ | 23 | [合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/) | 🔴 困难 | [py](<链表 Linked List/0023-合并K个升序链表.py>) | [🎬](<链表 Linked List/0023-合并K个升序链表.html>) |
| ✅ | 146 | [LRU 缓存](https://leetcode.cn/problems/lru-cache/) | 🟡 中等 | [py](<链表 Linked List/0146-LRU缓存.py>) | [🎬](<链表 Linked List/0146-LRU缓存.html>) |

## 二叉树 Binary Tree

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ✅ | 94 | [二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | 🟢 简单 | [py](<二叉树 Binary Tree/0094-二叉树的中序遍历.py>) | [🎬](<二叉树 Binary Tree/0094-二叉树的中序遍历.html>) |
| ✅ | 104 | [二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | 🟢 简单 | [py](<二叉树 Binary Tree/0104-二叉树的最大深度.py>) | [🎬](<二叉树 Binary Tree/0104-二叉树的最大深度.html>) |
| ✅ | 226 | [翻转二叉树](https://leetcode.cn/problems/invert-binary-tree/) | 🟢 简单 | [py](<二叉树 Binary Tree/0226-翻转二叉树.py>) | [🎬](<二叉树 Binary Tree/0226-翻转二叉树.html>) |
| ✅ | 101 | [对称二叉树](https://leetcode.cn/problems/symmetric-tree/) | 🟢 简单 | [py](<二叉树 Binary Tree/0101-对称二叉树.py>) | [🎬](<二叉树 Binary Tree/0101-对称二叉树.html>) |
| ✅ | 543 | [二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/) | 🟢 简单 | [py](<二叉树 Binary Tree/0543-二叉树的直径.py>) | [🎬](<二叉树 Binary Tree/0543-二叉树的直径.html>) |
| ✅ | 102 | [二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/) | 🟡 中等 | [py](<二叉树 Binary Tree/0102-二叉树的层序遍历.py>) | [🎬](<二叉树 Binary Tree/0102-二叉树的层序遍历.html>) |
| ✅ | 108 | [将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) | 🟢 简单 | [py](<二叉树 Binary Tree/0108-将有序数组转换为二叉搜索树.py>) | [🎬](<二叉树 Binary Tree/0108-将有序数组转换为二叉搜索树.html>) |
| ✅ | 98 | [验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree/) | 🟡 中等 | [py](<二叉树 Binary Tree/0098-验证二叉搜索树.py>) | [🎬](<二叉树 Binary Tree/0098-验证二叉搜索树.html>) |
| ✅ | 230 | [二叉搜索树中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/) | 🟡 中等 | [py](<二叉树 Binary Tree/0230-二叉搜索树中的第K小元素.py>) | [🎬](<二叉树 Binary Tree/0230-二叉搜索树中的第K小元素.html>) |
| ✅ | 199 | [二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view/) | 🟡 中等 | [py](<二叉树 Binary Tree/0199-二叉树的右视图.py>) | [🎬](<二叉树 Binary Tree/0199-二叉树的右视图.html>) |
| ✅ | 114 | [二叉树展开为链表](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) | 🟡 中等 | [py](<二叉树 Binary Tree/0114-二叉树展开为链表.py>) | [🎬](<二叉树 Binary Tree/0114-二叉树展开为链表.html>) |
| ✅ | 105 | [从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | 🟡 中等 | [py](<二叉树 Binary Tree/0105-从前序和中序遍历序列构造二叉树.py>) | [🎬](<二叉树 Binary Tree/0105-从前序和中序遍历序列构造二叉树.html>) |
| ✅ | 437 | [路径总和 III](https://leetcode.cn/problems/path-sum-iii/) | 🟡 中等 | [py](<二叉树 Binary Tree/0437-路径总和III.py>) | [🎬](<二叉树 Binary Tree/0437-路径总和III.html>) |
| ✅ | 236 | [二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) | 🟡 中等 | [py](<二叉树 Binary Tree/0236-二叉树的最近公共祖先.py>) | [🎬](<二叉树 Binary Tree/0236-二叉树的最近公共祖先.html>) |
| ✅ | 124 | [二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) | 🔴 困难 | [py](<二叉树 Binary Tree/0124-二叉树中的最大路径和.py>) | [🎬](<二叉树 Binary Tree/0124-二叉树中的最大路径和.html>) |

## 图论 Graph

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 200 | [岛屿数量](https://leetcode.cn/problems/number-of-islands/) | 🟡 中等 |  |  |
| ⬜ | 994 | [腐烂的橘子](https://leetcode.cn/problems/rotting-oranges/) | 🟡 中等 |  |  |
| ⬜ | 207 | [课程表](https://leetcode.cn/problems/course-schedule/) | 🟡 中等 |  |  |
| ⬜ | 208 | [实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree/) | 🟡 中等 |  |  |

## 回溯 Backtracking

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 46 | [全排列](https://leetcode.cn/problems/permutations/) | 🟡 中等 |  |  |
| ⬜ | 78 | [子集](https://leetcode.cn/problems/subsets/) | 🟡 中等 |  |  |
| ⬜ | 17 | [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | 🟡 中等 |  |  |
| ⬜ | 39 | [组合总和](https://leetcode.cn/problems/combination-sum/) | 🟡 中等 |  |  |
| ⬜ | 22 | [括号生成](https://leetcode.cn/problems/generate-parentheses/) | 🟡 中等 |  |  |
| ⬜ | 79 | [单词搜索](https://leetcode.cn/problems/word-search/) | 🟡 中等 |  |  |
| ⬜ | 131 | [分割回文串](https://leetcode.cn/problems/palindrome-partitioning/) | 🟡 中等 |  |  |
| ⬜ | 51 | [N 皇后](https://leetcode.cn/problems/n-queens/) | 🔴 困难 |  |  |

## 二分查找 Binary Search

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 35 | [搜索插入位置](https://leetcode.cn/problems/search-insert-position/) | 🟢 简单 |  |  |
| ⬜ | 74 | [搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/) | 🟡 中等 |  |  |
| ⬜ | 34 | [在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | 🟡 中等 |  |  |
| ⬜ | 33 | [搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | 🟡 中等 |  |  |
| ⬜ | 153 | [寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | 🟡 中等 |  |  |
| ⬜ | 4 | [寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | 🔴 困难 |  |  |

## 栈 Stack

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 20 | [有效的括号](https://leetcode.cn/problems/valid-parentheses/) | 🟢 简单 |  |  |
| ⬜ | 155 | [最小栈](https://leetcode.cn/problems/min-stack/) | 🟡 中等 |  |  |
| ⬜ | 394 | [字符串解码](https://leetcode.cn/problems/decode-string/) | 🟡 中等 |  |  |
| ⬜ | 739 | [每日温度](https://leetcode.cn/problems/daily-temperatures/) | 🟡 中等 |  |  |
| ⬜ | 84 | [柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram/) | 🔴 困难 |  |  |

## 堆 Heap

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 215 | [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) | 🟡 中等 |  |  |
| ⬜ | 347 | [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) | 🟡 中等 |  |  |
| ⬜ | 295 | [数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/) | 🔴 困难 |  |  |

## 贪心算法 Greedy

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 121 | [买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | 🟢 简单 |  |  |
| ⬜ | 55 | [跳跃游戏](https://leetcode.cn/problems/jump-game/) | 🟡 中等 |  |  |
| ⬜ | 45 | [跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) | 🟡 中等 |  |  |
| ⬜ | 763 | [划分字母区间](https://leetcode.cn/problems/partition-labels/) | 🟡 中等 |  |  |

## 动态规划 Dynamic Programming

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 70 | [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) | 🟢 简单 |  |  |
| ⬜ | 118 | [杨辉三角](https://leetcode.cn/problems/pascals-triangle/) | 🟢 简单 |  |  |
| ⬜ | 198 | [打家劫舍](https://leetcode.cn/problems/house-robber/) | 🟡 中等 |  |  |
| ⬜ | 279 | [完全平方数](https://leetcode.cn/problems/perfect-squares/) | 🟡 中等 |  |  |
| ⬜ | 322 | [零钱兑换](https://leetcode.cn/problems/coin-change/) | 🟡 中等 |  |  |
| ⬜ | 139 | [单词拆分](https://leetcode.cn/problems/word-break/) | 🟡 中等 |  |  |
| ⬜ | 300 | [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) | 🟡 中等 |  |  |
| ⬜ | 152 | [乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) | 🟡 中等 |  |  |
| ⬜ | 416 | [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) | 🟡 中等 |  |  |
| ⬜ | 32 | [最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/) | 🔴 困难 |  |  |

## 多维动态规划 Multidimensional DP

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 62 | [不同路径](https://leetcode.cn/problems/unique-paths/) | 🟡 中等 |  |  |
| ⬜ | 64 | [最小路径和](https://leetcode.cn/problems/minimum-path-sum/) | 🟡 中等 |  |  |
| ⬜ | 5 | [最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) | 🟡 中等 |  |  |
| ⬜ | 1143 | [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) | 🟡 中等 |  |  |
| ⬜ | 72 | [编辑距离](https://leetcode.cn/problems/edit-distance/) | 🟡 中等 |  |  |

## 技巧 Tricks

| 状态 | # | 题目 | 难度 | 代码 | 动画 |
|:-:|--:|---|:-:|:-:|:-:|
| ⬜ | 136 | [只出现一次的数字](https://leetcode.cn/problems/single-number/) | 🟢 简单 |  |  |
| ⬜ | 169 | [多数元素](https://leetcode.cn/problems/majority-element/) | 🟢 简单 |  |  |
| ⬜ | 75 | [颜色分类](https://leetcode.cn/problems/sort-colors/) | 🟡 中等 |  |  |
| ⬜ | 31 | [下一个排列](https://leetcode.cn/problems/next-permutation/) | 🟡 中等 |  |  |
| ⬜ | 287 | [寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number/) | 🟡 中等 |  |  |
<!-- PROGRESS:END -->
