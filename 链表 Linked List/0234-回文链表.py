from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"

class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用

class Solution:                                       # LeetCode 要求的解题类
    def isPalindrome(self, head: Optional[ListNode]) -> bool:  # 输入头节点，返回是否回文
        slow = fast = head                            # 快慢指针都从头节点出发
        while fast.next and fast.next.next:           # fast 还能再走两步才继续（and 短路，避免对 None 取 next）
            slow = slow.next                          # slow 每次走一步
            fast = fast.next.next                     # fast 每次走两步
        second = self.reverse(slow.next)              # slow 是前半段最后一个节点，反转它后面的部分
        p1, p2 = head, second                         # p1 从前半段开头出发，p2 从反转后的后半段开头出发
        result = True                                 # 先假设是回文
        while p2:                                     # 后半段不比前半段长，所以以 p2 走完为准
            if p1.val != p2.val:                      # 对应位置的值不同（比较的是值，不是节点）
                result = False                        # 不是回文
                break                                 # 跳出循环，但不直接 return，后面还要恢复链表
            p1 = p1.next                              # p1 往后走一步
            p2 = p2.next                              # p2 往后走一步
        slow.next = self.reverse(second)              # 把后半段再反转回来，接回前半段，恢复原链表
        return result                                 # 返回比较结果

    def reverse(self, head: Optional[ListNode]) -> Optional[ListNode]:  # 206 题的反转链表，作为辅助方法
        prev, curr = None, head                       # prev 是已反转部分的头，curr 是当前节点
        while curr:                                   # 还有节点没处理就继续
            nxt = curr.next                           # 先记住下一个节点
            curr.next = prev                          # 当前节点的箭头掉头
            prev = curr                               # 当前节点成为已反转部分的新头
            curr = nxt                                # 走到下一个节点
        return prev                                   # 返回反转后的头节点