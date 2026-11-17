from typing import List  # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行需要写）

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)     #数组转集合：去重，并让“某个数在不在”的查询变成O(1)
        longest = 0                  #记录目前找到的最长长度；空数组返回0
        for x in num_set:            #遍历集合里的每一个数（注意，是集合而非原数组）
            if x-1 not in num_set:   #x-1不存在，说明x是一段连续序列的起点
                cur = x              #cur表示当前延伸到哪个数，从起点x出发
                length =1            #当前这段的长度，起点自己段1个
                while cur + 1 in num_set:               #只要下一个数存在，就继续右延伸
                    cur += 1         #下一个数
                    length += 1      #对应长度加1
                longgest = max(longest, length)         #更新最长长度
        return longest