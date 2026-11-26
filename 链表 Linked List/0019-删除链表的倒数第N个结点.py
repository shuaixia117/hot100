import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"


class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用class Solution:
# LeetCode 要求的解题类
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:  # 删除倒数第 n 个，返回新的头
        dummy = ListNode(0, head)                     # 哑节点，放在头节点前面，保证头节点也有"前一个"
        fast = slow = dummy                           # 快慢指针都从哑节点出发
        for _ in range(n + 1):                        # fast 先走 n + 1 步
            fast = fast.next                          # 和 slow 拉开 n + 1 的距离
        while fast:                                   # 两个一起走，直到 fast 走出链表（变成 None）
            fast = fast.next                          # fast 走一步
            slow = slow.next                          # slow 也走一步，距离保持不变
        slow.next = slow.next.next                    # slow 停在被删节点的前一个，跳过被删节点
        return dummy.next                             # 返回真正的头（头节点可能已经被删掉）