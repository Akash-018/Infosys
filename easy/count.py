class Solution:
    def countdigits(self, n):
        count = 0
        for ch in n:
            if ch.isdigit():
                count += 1
        return count

# object creation
obj = Solution()

# function call
print(obj.countdigits("879"))
