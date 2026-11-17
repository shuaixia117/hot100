class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        temp = set()  # 窗口内的字符集合，用于 O(1) 判断是否重复
        left = 0  # 窗口左边界（闭区间）
        length = 0  # 目前见过的最长合法窗口长度
        for right, char in enumerate(s):  # right 是右边界下标，char = s[right]
            while char in temp:  # 新字符与窗口冲突 → 持续收缩
                temp.remove(s[left])  # 踢掉最左边的字符
                left += 1  # 左边界右移
            temp.add(char)  # 此时窗口无冲突，安全加入新字符
            length = max(length, right + 1 - left)  # 闭区间 [left, right] 的长度
        return length
