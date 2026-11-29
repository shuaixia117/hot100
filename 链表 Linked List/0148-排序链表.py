import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"


class ListNode:                                       # 链表节点类（LeetCode 已提供，本地要自己写）
    def __init__(self, val=0, next=None):             # 构造函数：val 是值，next 是下一个节点
        self.val = val                                # 保存节点的值
        self.next = next                              # 保存指向下一个节点的引用

class Solution:                                       # LeetCode 要求的解题类
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:  # 返回排序后的头节点
        length = 0                                    # 先数出链表长度
        p = head                                      # 用 p 去数，不动 head
        while p:                                      # 走到 None 为止
            length += 1                               # 每经过一个节点，长度加 1
            p = p.next                                # 往后走一步
        dummy = ListNode(0, head)                     # 哑节点，每一轮都从它后面开始处理
        size = 1                                      # 当前每段的长度，从 1 开始
        while size < length:                          # 段长还小于链表长度，就继续合并
            prev = dummy                              # prev：已经合并好的部分的最后一个节点
            curr = dummy.next                         # curr：还没处理的部分的开头
            while curr:                               # 这一轮里，两段两段地处理，直到处理完
                left = curr                           # 第一段的开头
                right = self.split(left, size)        # 从 left 切下 size 个节点，right 是第二段的开头
                curr = self.split(right, size)        # 从 right 再切下 size 个节点，curr 是剩余部分的开头
                prev.next = self.merge(left, right)   # 合并两段，接到已合并部分的后面
                while prev.next:                      # 让 prev 走到刚合并好的这一段的末尾
                    prev = prev.next                  # 往后走一步
            size *= 2                                 # 下一轮段长翻倍
        return dummy.next                             # 返回排好序的链表的头

    def split(self, head: Optional[ListNode], size: int) -> Optional[ListNode]:  # 从 head 数 size 个节点切断，返回剩余部分的开头
        for _ in range(size - 1):                     # 走 size - 1 步，到达第 size 个节点
            if head is None:                          # 节点不够 size 个
                break                                 # 提前停下
            head = head.next                          # 往后走一步
        if head is None:                              # 已经走到末尾，后面没有剩余部分
            return None                               # 返回 None
        rest = head.next                              # 记下剩余部分的开头
        head.next = None                              # 在第 size 个节点后面切断
        return rest                                   # 返回剩余部分的开头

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



    ### 暴力解法：
        nums = []
        p = head
        while p:
            nums.append(p.val)
            p = p.next

        nums.sort()

        p = head
        for i in range(len(nums)):
            p.val = nums[i]
            p = p.next
        return head
