import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"

class ListNode:                                       # 链表节点类（本题 LeetCode 提供的版本）
    def __init__(self, x):                            # 构造函数，x 是节点的值
        self.val = x                                  # 保存节点的值
        self.next = None                              # 指向下一个节点，默认没有class Solution:

class Solution:                                       # LeetCode 要求的解题类
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:  # 返回入环节点，无环返回 None
        slow = fast = head                            # 快慢指针都从头节点出发
        while fast and fast.next:                     # fast 还能跳两步才继续；跳不了说明无环
            slow = slow.next                          # slow 每次走一步
            fast = fast.next.next                     # fast 每次走两步
            if slow is fast:                          # 第一次相遇：确认有环，进入第二阶段
                p = head                              # 新指针 p 从头节点出发
                while p is not slow:                  # 先比较再移动：入口可能就是头节点本身
                    p = p.next                        # p 每次走一步
                    slow = slow.next                  # slow 从相遇点出发，也每次走一步
                return p                              # 第二次相遇的位置就是入环点
        return None                                   # fast 走到了尽头，没有环