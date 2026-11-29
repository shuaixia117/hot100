from typing import List, Optional                     # 类型提示：List 表示列表，Optional 表示"可能是 None"


class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用
class Solution:                                       # LeetCode 要求的解题类
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:  # 返回合并后的头节点
        if not lists:                                 # 一条链表都没有（示例 2）
            return None                               # 结果为空
        while len(lists) > 1:                         # 还剩不止一条，就继续两两合并
            merged = []                               # 存放这一轮合并的结果
            for i in range(0, len(lists), 2):         # i 取 0, 2, 4, ……，每次取相邻两条
                l1 = lists[i]                         # 这一对的第一条
                l2 = lists[i + 1] if i + 1 < len(lists) else None  # 第二条；条数为奇数时，落单的那条和 None 合并
                merged.append(self.merge(l1, l2))     # 合并这一对，结果放进 merged
            lists = merged                            # 下一轮处理这一轮的合并结果，条数约减半
        return lists[0]                               # 只剩一条，就是最终结果（示例 3 中它是 None）

    def merge(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:  # 21 题：合并两条有序链表
        dummy = tail = ListNode()                     # 哑节点作为挂钩，tail 指向新链表的末尾
        while l1 and l2:                              # 两条都还有节点时才需要比较
            if l1.val <= l2.val:                      # l1 当前节点更小
                tail.next = l1                        # 接上 l1 的当前节点
                l1 = l1.next                          # l1 往后走
            else:                                     # l2 当前节点更小
                tail.next = l2                        # 接上 l2 的当前节点
                l2 = l2.next                          # l2 往后走
            tail = tail.next                          # tail 移到新的末尾
        tail.next = l1 if l1 else l2                  # 剩下的那条整条接上
        return dummy.next                             # 跳过哑节点，返回合并后的头