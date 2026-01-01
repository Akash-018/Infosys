class Solution:
    def countDistinctSubstrings(self, s, k):
        n = len(s)
        result = set()

        for i in range(n):
            freq = {}
            unique = 0

            for j in range(i, n):
                if s[j] not in freq:
                    freq[s[j]] = 1
                    unique += 1
                else:
                    freq[s[j]] += 1

                if unique == k:
                    result.add(s[i:j+1])
                elif unique > k:
                    break

        return len(result)


obj = Solution()
print(obj.countDistinctSubstrings("abcbdfgcheaa", 2))
