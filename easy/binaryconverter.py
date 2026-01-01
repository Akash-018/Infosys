class solution:
    def binary(self, n):
        result = ""
        if n == 0:
            return "0"
        while n > 0:
            result = str(n % 2) + result
            n = n // 2
        return result.zfill(30)
obj = solution()
print(obj.binary(2))