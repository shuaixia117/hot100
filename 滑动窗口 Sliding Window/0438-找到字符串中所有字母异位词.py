from typing import List

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n, m = len(s), len(p)          # n: s 的长度；m: p 的长度，也是窗口的固定长度
        ans = []                       # 存放所有符合条件的起始索引

        p_count = [0] * 26             # p 中每个字母出现的次数，下标 0~25 对应 'a'~'z'
        for c in p:                    # 遍历 p 的每个字符
            p_count[ord(c) - ord('a')] += 1   # 把字符映射成下标，对应计数 +1

        win_count = [0] * 26           # 当前窗口中每个字母出现的次数
        for right in range(n):         # right: 窗口右边界，每轮右移一格
            win_count[ord(s[right]) - ord('a')] += 1   # 新字符 s[right] 进入窗口
            left = right - m + 1       # 窗口左边界：保证 [left, right] 长度恰好为 m
            if left > 0:               # left > 0 说明窗口左边有字符需要移出
                win_count[ord(s[left - 1]) - ord('a')] -= 1   # 把刚离开窗口的 s[left-1] 计数 -1
            if left >= 0 and win_count == p_count:   # 窗口已满（长度为 m）且词频完全相同
                ans.append(left)       # 记录这个窗口的起始索引
        return ans                     # 返回所有起始索引