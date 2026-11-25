import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"

class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用

class Solution:                                       # LeetCode 要求的解题类
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:  # 返回合并后的头节点
        dummy = ListNode()                            # 哑节点：新链表的临时挂钩，本身的值没用
        tail = dummy                                  # tail 始终指向新链表的最后一个节点
        while list1 and list2:                        # 两条链表都还有节点时，才需要比较
            if list1.val <= list2.val:                # list1 当前节点更小（相等时取哪个都对）
                tail.next = list1                     # 把 list1 的当前节点接到新链表尾巴上
                list1 = list1.next                    # list1 往后走一步
            else:                                     # 否则 list2 当前节点更小
                tail.next = list2                     # 把 list2 的当前节点接到新链表尾巴上
                list2 = list2.next                    # list2 往后走一步
            tail = tail.next                          # tail 移到新链表的新尾巴
        tail.next = list1 if list1 else list2         # 至少一条已经空了，把没空的那条整条接上
        return dummy.next                             # 跳过哑节点，返回真正的头节点