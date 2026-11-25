from collections import deque  # 双端队列：两头进出都是 O(1)


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque()                        # 单调队列：存下标，对应的值从队头到队尾递减
        ans = []                           # 每个窗口的最大值
        for i, x in enumerate(nums):       # i 是这一步新进入窗口的元素下标
            while q and nums[q[-1]] <= x:  # 队尾的数不比 x 大，它以后永远当不了最大值
                q.pop()                    # 从队尾扔掉
            q.append(i)                    # 新元素的下标放到队尾
            if q[0] <= i - k:              # 当前窗口是 [i-k+1, i]，队头下标已经滑出窗口
                q.popleft()                # 从队头移除
            if i >= k - 1:                 # 窗口已经凑满 k 个元素
                ans.append(nums[q[0]])     # 队头就是当前窗口的最大值
        return ans                         # 返回所有窗口的最大值