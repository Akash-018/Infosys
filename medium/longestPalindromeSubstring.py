class Solution:
    def lpali(self, s):
        if not s:
            return ""

        start = 0
        max_len = 1

        def expand(left, right):
            nonlocal start, max_len
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > max_len:
                    start = left
                    max_len = right - left + 1
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)       # odd length palindrome
            expand(i, i + 1)   # even length palindrome

        return s[start:start + max_len]


obj = Solution()
print(obj.lpali("forgeeksskeegfor"))
print(obj.lpali("hotoohottohoohot"))  # Additional test case
print(obj.lpali(""))          # Edge case: empty string