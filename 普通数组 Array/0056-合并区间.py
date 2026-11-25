class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])               # 按起点从小到大排序
        merged = []                                      # 存放合并好的区间
        for start, end in intervals:                     # 依次取出每个区间的起点和终点
            if merged and start <= merged[-1][1]:        # 和最后一个合并区间重叠
                merged[-1][1] = max(merged[-1][1], end)  # 合并：终点取两者中较大的
            else:                                        # merged 为空，或者不重叠
                merged.append([start, end])              # 作为一个新区间加入
        return merged                                    # 返回合并后的结果