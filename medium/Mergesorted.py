class Solution:
    def mergeArrays(self, a, b):
        n = len(a)
        m = len(b)

        merged = a + b
        merged.sort()

        a[:] = merged[:n]
        b[:] = merged[n:]

        return a, b


obj = Solution()
a = [2, 4, 7, 10]
b = [2, 3]

print(obj.mergeArrays(a, b))
