from typing import Optional                           # 导入 Optional，表示返回值"可能是节点，也可能是 None"


class ListNode:                                       # 链表节点类（LeetCode 已提供，本地运行要自己写）
    def __init__(self, x):                            # 构造函数，x 是节点的值
        self.val = x                                  # 节点存的值
        self.next = None                              # 指向下一个节点，默认没有


class Solution:                                       # LeetCode 要求的解题类
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:  # 返回相交起点或 None
        pA, pB = headA, headB                         # 两个指针分别从 A、B 的头出发
        while pA is not pB:                           # 只要两指针不是同一个节点，就继续走
            pA = pA.next if pA else headB             # pA 没到 None 就前进一步；到了 None 就跳到 B 的头
            pB = pB.next if pB else headA             # pB 没到 None 就前进一步；到了 None 就跳到 A 的头
        return pA                                     # 此时 pA 和 pB 相同：要么是相交起点，要么都是 None
