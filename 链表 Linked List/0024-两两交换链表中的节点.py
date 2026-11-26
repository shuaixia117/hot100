import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"

class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用

class Solution:                                       # LeetCode 要求的解题类
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:  # 返回交换后的头节点
        dummy = ListNode(0, head)                     # 哑节点，让第一对前面也有一个"prev"
        prev = dummy                                  # prev：待交换的这一对前面的那个节点
        while prev.next and prev.next.next:           # prev 后面还凑得出一对，才交换
            first = prev.next                         # 这一对的第一个节点
            second = prev.next.next                   # 这一对的第二个节点
            first.next = second.next                  # ① first 指向下一对的开头（必须在 ② 之前）
            second.next = first                       # ② second 指向 first，两者交换完成
            prev.next = second                        # ③ 前面的节点改为指向 second
            prev = first                              # first 现在在这一对的后面，成为下一对的 prev
        return dummy.next                             # 返回真正的头（原来的第二个节点）