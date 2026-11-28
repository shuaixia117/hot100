#!/usr/bin/env python3
"""扫描仓库里的题解 (.py) 和动画 (.html)，自动更新 README.md 里的进度表。

用法（在仓库根目录）:
    python3 update_readme.py

匹配规则（文件放在哪个文件夹都可以）:
  1. 优先按题名匹配: 文件名去掉数字和分类名后，剩下的部分等于官方题名
     （忽略空格、括号、大小写），例如 `两数之和.py`、`01-哈希-1-两数之和.html`、
     `0001-两数之和.py` 都能匹配到第 1 题。推荐命名: `分类/0001-两数之和.py`。
  2. 题名匹配不上时，按文件名里的题号匹配。
  3. 两种都匹配不上的文件会打印出来，方便你检查文件名。

README 里只有 <!-- PROGRESS:START --> 和 <!-- PROGRESS:END --> 之间的内容会被重写，
这两个标记之外你可以随便改。
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
README = os.path.join(ROOT, "README.md")
START, END = "<!-- PROGRESS:START -->", "<!-- PROGRESS:END -->"
SKIP_DIRS = {".git", ".idea", ".vscode", ".venv", "venv", "__pycache__", "node_modules"}
SELF = os.path.basename(__file__)

E, M, H = "🟢 简单", "🟡 中等", "🔴 困难"

# LeetCode Hot 100 官方分类与顺序: (题号, 题名, slug, 难度)
PROBLEMS = [
    ("哈希", [
        (1, "两数之和", "two-sum", E),
        (49, "字母异位词分组", "group-anagrams", M),
        (128, "最长连续序列", "longest-consecutive-sequence", M),
    ]),
    ("双指针", [
        (283, "移动零", "move-zeroes", E),
        (11, "盛最多水的容器", "container-with-most-water", M),
        (15, "三数之和", "3sum", M),
        (42, "接雨水", "trapping-rain-water", H),
    ]),
    ("滑动窗口", [
        (3, "无重复字符的最长子串", "longest-substring-without-repeating-characters", M),
        (438, "找到字符串中所有字母异位词", "find-all-anagrams-in-a-string", M),
    ]),
    ("子串", [
        (560, "和为 K 的子数组", "subarray-sum-equals-k", M),
        (239, "滑动窗口最大值", "sliding-window-maximum", H),
        (76, "最小覆盖子串", "minimum-window-substring", H),
    ]),
    ("普通数组", [
        (53, "最大子数组和", "maximum-subarray", M),
        (56, "合并区间", "merge-intervals", M),
        (189, "轮转数组", "rotate-array", M),
        (238, "除自身以外数组的乘积", "product-of-array-except-self", M),
        (41, "缺失的第一个正数", "first-missing-positive", H),
    ]),
    ("矩阵", [
        (73, "矩阵置零", "set-matrix-zeroes", M),
        (54, "螺旋矩阵", "spiral-matrix", M),
        (48, "旋转图像", "rotate-image", M),
        (240, "搜索二维矩阵 II", "search-a-2d-matrix-ii", M),
    ]),
    ("链表", [
        (160, "相交链表", "intersection-of-two-linked-lists", E),
        (206, "反转链表", "reverse-linked-list", E),
        (234, "回文链表", "palindrome-linked-list", E),
        (141, "环形链表", "linked-list-cycle", E),
        (142, "环形链表 II", "linked-list-cycle-ii", M),
        (21, "合并两个有序链表", "merge-two-sorted-lists", E),
        (2, "两数相加", "add-two-numbers", M),
        (19, "删除链表的倒数第 N 个结点", "remove-nth-node-from-end-of-list", M),
        (24, "两两交换链表中的节点", "swap-nodes-in-pairs", M),
        (25, "K 个一组翻转链表", "reverse-nodes-in-k-group", H),
        (138, "随机链表的复制", "copy-list-with-random-pointer", M),
        (148, "排序链表", "sort-list", M),
        (23, "合并 K 个升序链表", "merge-k-sorted-lists", H),
        (146, "LRU 缓存", "lru-cache", M),
    ]),
    ("二叉树", [
        (94, "二叉树的中序遍历", "binary-tree-inorder-traversal", E),
        (104, "二叉树的最大深度", "maximum-depth-of-binary-tree", E),
        (226, "翻转二叉树", "invert-binary-tree", E),
        (101, "对称二叉树", "symmetric-tree", E),
        (543, "二叉树的直径", "diameter-of-binary-tree", E),
        (102, "二叉树的层序遍历", "binary-tree-level-order-traversal", M),
        (108, "将有序数组转换为二叉搜索树", "convert-sorted-array-to-binary-search-tree", E),
        (98, "验证二叉搜索树", "validate-binary-search-tree", M),
        (230, "二叉搜索树中第 K 小的元素", "kth-smallest-element-in-a-bst", M),
        (199, "二叉树的右视图", "binary-tree-right-side-view", M),
        (114, "二叉树展开为链表", "flatten-binary-tree-to-linked-list", M),
        (105, "从前序与中序遍历序列构造二叉树", "construct-binary-tree-from-preorder-and-inorder-traversal", M),
        (437, "路径总和 III", "path-sum-iii", M),
        (236, "二叉树的最近公共祖先", "lowest-common-ancestor-of-a-binary-tree", M),
        (124, "二叉树中的最大路径和", "binary-tree-maximum-path-sum", H),
    ]),
    ("图论", [
        (200, "岛屿数量", "number-of-islands", M),
        (994, "腐烂的橘子", "rotting-oranges", M),
        (207, "课程表", "course-schedule", M),
        (208, "实现 Trie (前缀树)", "implement-trie-prefix-tree", M),
    ]),
    ("回溯", [
        (46, "全排列", "permutations", M),
        (78, "子集", "subsets", M),
        (17, "电话号码的字母组合", "letter-combinations-of-a-phone-number", M),
        (39, "组合总和", "combination-sum", M),
        (22, "括号生成", "generate-parentheses", M),
        (79, "单词搜索", "word-search", M),
        (131, "分割回文串", "palindrome-partitioning", M),
        (51, "N 皇后", "n-queens", H),
    ]),
    ("二分查找", [
        (35, "搜索插入位置", "search-insert-position", E),
        (74, "搜索二维矩阵", "search-a-2d-matrix", M),
        (34, "在排序数组中查找元素的第一个和最后一个位置", "find-first-and-last-position-of-element-in-sorted-array", M),
        (33, "搜索旋转排序数组", "search-in-rotated-sorted-array", M),
        (153, "寻找旋转排序数组中的最小值", "find-minimum-in-rotated-sorted-array", M),
        (4, "寻找两个正序数组的中位数", "median-of-two-sorted-arrays", H),
    ]),
    ("栈", [
        (20, "有效的括号", "valid-parentheses", E),
        (155, "最小栈", "min-stack", M),
        (394, "字符串解码", "decode-string", M),
        (739, "每日温度", "daily-temperatures", M),
        (84, "柱状图中最大的矩形", "largest-rectangle-in-histogram", H),
    ]),
    ("堆", [
        (215, "数组中的第K个最大元素", "kth-largest-element-in-an-array", M),
        (347, "前 K 个高频元素", "top-k-frequent-elements", M),
        (295, "数据流的中位数", "find-median-from-data-stream", H),
    ]),
    ("贪心算法", [
        (121, "买卖股票的最佳时机", "best-time-to-buy-and-sell-stock", E),
        (55, "跳跃游戏", "jump-game", M),
        (45, "跳跃游戏 II", "jump-game-ii", M),
        (763, "划分字母区间", "partition-labels", M),
    ]),
    ("动态规划", [
        (70, "爬楼梯", "climbing-stairs", E),
        (118, "杨辉三角", "pascals-triangle", E),
        (198, "打家劫舍", "house-robber", M),
        (279, "完全平方数", "perfect-squares", M),
        (322, "零钱兑换", "coin-change", M),
        (139, "单词拆分", "word-break", M),
        (300, "最长递增子序列", "longest-increasing-subsequence", M),
        (152, "乘积最大子数组", "maximum-product-subarray", M),
        (416, "分割等和子集", "partition-equal-subset-sum", M),
        (32, "最长有效括号", "longest-valid-parentheses", H),
    ]),
    ("多维动态规划", [
        (62, "不同路径", "unique-paths", M),
        (64, "最小路径和", "minimum-path-sum", M),
        (5, "最长回文子串", "longest-palindromic-substring", M),
        (1143, "最长公共子序列", "longest-common-subsequence", M),
        (72, "编辑距离", "edit-distance", M),
    ]),
    ("技巧", [
        (136, "只出现一次的数字", "single-number", E),
        (169, "多数元素", "majority-element", E),
        (75, "颜色分类", "sort-colors", M),
        (31, "下一个排列", "next-permutation", M),
        (287, "寻找重复数", "find-the-duplicate-number", M),
    ]),
]

# 文件名和官方题名写法不一样时，在这里加别名: "你的写法": 题号
# 例如 {"盛水最多的容器": 11}
ALIASES = {}

# 分类文件夹的英文名：文件夹统一命名为「中文 英文」，例如「双指针 Two Pointers」
EN = {
    "哈希": "Hash", "双指针": "Two Pointers", "滑动窗口": "Sliding Window", "子串": "Substring",
    "普通数组": "Array", "矩阵": "Matrix", "链表": "Linked List", "二叉树": "Binary Tree",
    "图论": "Graph", "回溯": "Backtracking", "二分查找": "Binary Search", "栈": "Stack",
    "堆": "Heap", "贪心算法": "Greedy", "动态规划": "Dynamic Programming",
    "多维动态规划": "Multidimensional DP", "技巧": "Tricks",
}

CATEGORIES = {cat for cat, _ in PROBLEMS}


def folder(cat):
    """分类对应的文件夹名，例如「双指针 Two Pointers」。"""
    return f"{cat} {EN[cat]}"


def anchor(text):
    """GitHub 标题锚点：小写、去掉标点、空格换成连字符。"""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def norm(s):
    """去掉空格、括号、连接符，统一大小写，方便比较题名。"""
    return re.sub(r"[\s()（）\[\]【】_\-·.]", "", s).lower()


BY_TITLE = {norm(t): n for _, ps in PROBLEMS for n, t, _, _ in ps}
BY_TITLE.update({norm(k): v for k, v in ALIASES.items()})
ALL_NUMS = {n for _, ps in PROBLEMS for n, _, _, _ in ps}


def match(stem):
    """根据文件名(不含扩展名)找到题号，找不到返回 None。"""
    tokens = [t for t in re.split(r"[-_.\s]+", stem) if t]
    words = [t for t in tokens if not t.isdigit() and t not in CATEGORIES]
    if words and norm("".join(words)) in BY_TITLE:
        return BY_TITLE[norm("".join(words))]
    for t in reversed(tokens):  # 题号通常在序号后面，所以从后往前找
        if t.isdigit() and int(t) in ALL_NUMS:
            return int(t)
    return None


def scan():
    code, anim, unmatched, empty = {}, {}, [], []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for f in sorted(filenames):
            stem, ext = os.path.splitext(f)
            if ext not in (".py", ".html") or f == SELF:
                continue
            rel = os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/")
            n = match(stem)
            if n is None:
                unmatched.append(rel)
                continue
            if ext == ".py" and not open(os.path.join(dirpath, f), encoding="utf-8").read().strip():
                empty.append(rel)  # 空文件只是占位，不算完成
                continue
            target = code if ext == ".py" else anim
            target.setdefault(n, []).append(rel)
    return code, anim, unmatched, empty


def link(label, path):
    return f"[{label}](<{path}>)"


def render(code, anim):
    total = sum(len(ps) for _, ps in PROBLEMS)
    done_all = sum(1 for _, ps in PROBLEMS for p in ps if p[0] in code)
    anim_all = sum(1 for _, ps in PROBLEMS for p in ps if p[0] in anim)
    pct = done_all * 100 // total
    bar = "█" * (pct // 5) + "░" * (20 - pct // 5)

    out = [
        "## 总进度",
        "",
        f"`{bar}` **{done_all} / {total}**（{pct}%）　·　🎬 动画 {anim_all} 个",
        "",
        "| 分类 | 已完成 | 动画 |",
        "|---|:-:|:-:|",
    ]
    for cat, ps in PROBLEMS:
        d = sum(1 for p in ps if p[0] in code)
        a = sum(1 for p in ps if p[0] in anim)
        mark = " ✅" if d == len(ps) else ""
        out.append(f"| [{folder(cat)}](#{anchor(folder(cat))}) | {d} / {len(ps)}{mark} | {a or ''} |")
    out.append(f"| **合计** | **{done_all} / {total}** | **{anim_all}** |")

    for cat, ps in PROBLEMS:
        out += ["", f"## {folder(cat)}", "",
                "| 状态 | # | 题目 | 难度 | 代码 | 动画 |",
                "|:-:|--:|---|:-:|:-:|:-:|"]
        for n, title, slug, diff in ps:
            c = " ".join(link("py", p) for p in code.get(n, []))
            a = " ".join(link("🎬", p) for p in anim.get(n, []))
            status = "✅" if n in code else "⬜"
            out.append(f"| {status} | {n} | [{title}](https://leetcode.cn/problems/{slug}/) | {diff} | {c} | {a} |")
    return "\n".join(out)


DEFAULT_HEADER = """# LeetCode Hot 100

我自己的 [LeetCode Hot 100](https://leetcode.cn/studyplan/top-100-liked/) 练习记录：Python 题解 + HTML 动画（便于理解思路）。

> 进度表由 `python3 update_readme.py` 自动生成，加完新题后运行一次即可。
"""


def main():
    code, anim, unmatched, empty = scan()
    block = f"{START}\n{render(code, anim)}\n{END}"

    old = open(README, encoding="utf-8").read() if os.path.exists(README) else ""
    if START in old and END in old:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, old, flags=re.S)
    else:
        new = DEFAULT_HEADER + "\n" + block + "\n"

    if new != old:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README.md 已更新")
    else:
        print("README.md 无变化")

    total = sum(len(ps) for _, ps in PROBLEMS)
    print(f"题解 {len(code)} / {total}，动画 {len(anim)} 个")
    if empty:
        print("\n📝 以下题解文件还是空的，暂不计入进度:")
        for p in empty:
            print("   ", p)
    if unmatched:
        print("\n⚠️  以下文件没匹配到任何题目，检查一下文件名（或在 ALIASES 里加别名）:")
        for p in unmatched:
            print("   ", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
