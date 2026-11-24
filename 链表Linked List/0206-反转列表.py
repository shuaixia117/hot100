from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"


class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用


class Solution:                                       # LeetCode 要求的解题类
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:  # 输入头节点，返回反转后的头节点
        prev = None                                   # prev：已反转部分的头，一开始什么都没有
        curr = head                                   # curr：当前要处理的节点，从原链表的头开始
        while curr:                                   # 只要还有节点没处理
            nxt = curr.next                           # ① 先记住下一个节点
            curr.next = prev                          # ② 把当前节点的箭头掉头
            prev = curr                               # ③ 当前节点成为已反转部分的新头
            curr = nxt                                # ④ 走到之前记住的下一个节点
        return prev                                   # prev 就是新链表的头