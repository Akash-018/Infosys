class Solution:
    def frequency(self, arr):
        freq = {}

        for x in arr:
            freq[x] = freq.get(x, 0) + 1

        result = []
        for key in sorted(freq):
            result.append([key, freq[key]])

        return result


obj = Solution()
print(obj.frequency([10, 20, 10, 5, 20]))
