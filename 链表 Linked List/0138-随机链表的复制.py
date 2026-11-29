
class Solution:                                       # LeetCode 要求的解题类
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':  # 返回复制链表的头节点
        old_to_new = {None: None}                     # 对照表：旧节点 → 新节点；None 对应 None，省去判空
        p = head                                      # p 从原链表的头开始
        while p:                                      # 第一趟：只造新节点，先不连线
            old_to_new[p] = Node(p.val)               # 为每个旧节点造一个值相同的新节点，记进对照表
            p = p.next                                # 往后走一步
        p = head                                      # p 回到原链表的头
        while p:                                      # 第二趟：所有新节点都已存在，开始连线
            old_to_new[p].next = old_to_new[p.next]   # 新节点的 next = 旧节点 next 对应的新节点
            old_to_new[p].random = old_to_new[p.random]  # 新节点的 random = 旧节点 random 对应的新节点
            p = p.next                                # 往后走一步
        return old_to_new[head]                       # 旧头对应的新头；head 为 None 时正好返回 None