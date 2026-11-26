import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"

class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用

class Solution:                                       # LeetCode 要求的解题类
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:  # 返回表示和的链表
        dummy = ListNode()                            # 哑节点：结果链表的临时挂钩
        tail = dummy                                  # tail 始终指向结果链表的最后一个节点
        carry = 0                                     # 进位，一开始没有进位
        while l1 or l2 or carry:                      # 还有数位没加完，或者还有进位没处理，就继续
            x = l1.val if l1 else 0                   # l1 这一位的数字；l1 已经走完就当作 0
            y = l2.val if l2 else 0                   # l2 这一位的数字；l2 已经走完就当作 0
            total = x + y + carry                     # 本位和 = 两个数字 + 上一位的进位
            tail.next = ListNode(total % 10)          # 这一位写下 total 的个位数，新建节点接到尾巴
            tail = tail.next                          # tail 移到新的尾巴
            carry = total // 10                       # 新的进位（只可能是 0 或 1）
            l1 = l1.next if l1 else None              # l1 往后走一位；已经走完就保持 None
            l2 = l2.next if l2 else None              # l2 往后走一位；已经走完就保持 None
        return dummy.next                             # 跳过哑节点，返回结果链表的头