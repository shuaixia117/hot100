import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"


class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用

class Solution:                                       # LeetCode 要求的解题类
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:  # 返回翻转后的头节点
        dummy = ListNode(0, head)                     # 哑节点，让第一组前面也有一个 prev_tail
        prev_tail = dummy                             # prev_tail：这一组前面的节点（上一组的末尾）
        while True:                                   # 一组一组地处理，不够 k 个时在循环内部 return
            kth = prev_tail                           # 从 prev_tail 出发，去找这一组的第 k 个节点
            for _ in range(k):                        # 往后走 k 步
                kth = kth.next                        # 走一步
                if kth is None:                       # 中途走到 None，说明剩下的不够 k 个
                    return dummy.next                 # 剩余节点保持原样，直接返回结果
            group_head = prev_tail.next               # 这一组的第一个节点（翻转后变成组尾）
            next_head = kth.next                      # 下一组的第一个节点，先记下来
            prev, curr = next_head, group_head        # 206 的翻转，但 prev 从 next_head 开始，翻转后组尾自动接上下一组
            while curr is not next_head:              # 只翻转这一组，走到下一组开头就停
                nxt = curr.next                       # 先记住下一个节点
                curr.next = prev                      # 当前节点的箭头掉头
                prev = curr                           # prev 前进到当前节点
                curr = nxt                            # curr 前进到下一个节点
            prev_tail.next = kth                      # 前面的节点接上翻转后的新组头（原来的第 k 个）
            prev_tail = group_head                    # 原来的组头现在是组尾，成为下一组的 prev_tail