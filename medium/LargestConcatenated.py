from functools import cmp_to_key

class Solution:
    def largestNumber(self, arr):
        # Convert all numbers to string
        arr = list(map(str, arr))

        # Custom comparator
        def compare(a, b):
            if a + b > b + a:
                return -1   # a comes before b
            else:
                return 1    # b comes before a

        # Sort using custom logic
        arr.sort(key=cmp_to_key(compare))

        # Edge case: if largest number is "0"
        if arr[0] == "0":
            return "0"

        return "".join(arr)


obj = Solution()
print(obj.largestNumber([90,80,70,60,50]))
print(obj.largestNumber([54, 546, 548, 60]))  # Additional test case