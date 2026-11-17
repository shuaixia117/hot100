from collections import defaultdict  # 导入 defaultdict：访问不存在的 key 时会自动创建默认值
from typing import List              # 导入 List 用于类型标注（LeetCode 已自动导入，本地运行需要写）

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # 哈希表，key作为指纹（排序sorted之后的字符串），value是这一组的原字符串列表
        group = defaultdict(list) #遍历输入里的每一个字符串
        for s in strs: #遍历输入里的每一个字符串#字母排序之后拼回字符串作为指纹，异位词的指纹一定相同
            key = "".join(sorted(s)) #字母排序之后拼回字符串作为指纹，异位词的指纹一定相同
            group[key].append(s) #将原字符串s，放进对应指纹的组里
        return list(group.values()) #取出所有的组，转成列表返回