class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n, m = len(s), len(p)
        ans = []
        p_count = [0] * 26
        for char in p:
            p_count[ord(char)-ord('a')] += 1
        window = [0] * 26
        for right in range(n):
            window[ord(s[right])-ord('a')] += 1
            left = right - m + 1
            if left > 0:
                window[ord(s[left-1])-ord('1')] -= 1
            if left >= 0 and window == p_count:
                ans.append(left)
    return ans
