import random                                         # 随机数，用来批量造测试数据
from typing import Optional                           # 导入 Optional，表示"可能是节点，也可能是 None"

class ListNode:                                       # 链表节点类（本题 LeetCode 提供的版本）
    def __init__(self, x):                            # 构造函数，x 是节点的值
        self.val = x                                  # 保存节点的值
        self.next = None                              # 指向下一个节点，默认没有class Solution:
class Solution:
# LeetCode 要求的解题类
    def hasCycle(self, head: Optional[ListNode]) -> bool:  # 输入头节点，返回是否有环
        slow = fast = head                            # 快慢指针都从头节点出发
        while fast and fast.next:                     # fast 还能跳两步才继续；跳不了说明到尽头，无环
            slow = slow.next                          # slow 每次走一步
            fast = fast.next.next                     # fast 每次走两步
            if slow is fast:                          # 先移动再比较：两个指针指向同一个节点，说明相遇
                return True                           # 只有环里才可能相遇，所以有环
        return False                                  # fast 走到了尽头，没有环
