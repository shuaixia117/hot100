from collections import Counter  # 统计每个字符出现的次数


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)                       # need[c]：t 中 c 的个数减去窗口中 c 的个数
        missing = len(t)                        # 还差几个字符没凑齐（重复的分别算）
        left = 0                                # 窗口左端
        best_start, best_len = 0, float('inf')  # 目前最短窗口的起点和长度
        for right, c in enumerate(s):           # 右指针逐个把字符加入窗口
            if need[c] > 0:                     # c 是 t 需要的，而且还没凑够
                missing -= 1                    # 这次加入填上了一个缺口
            need[c] -= 1                        # 窗口里多了一个 c
            while missing == 0:                 # 窗口已经覆盖 t，尝试从左边收缩
                if right - left + 1 < best_len: # 当前窗口比记录的更短
                    best_start, best_len = left, right - left + 1  # 更新答案
                d = s[left]                     # 准备移出窗口的字符
                need[d] += 1                    # 窗口里少了一个 d
                if need[d] > 0:                 # 移出后 d 又不够了
                    missing += 1                # 多了一个缺口，窗口不再覆盖 t
                left += 1                       # 左指针右移
        return "" if best_len == float('inf') else s[best_start:best_start + best_len]  # 没找到返回空串