class solution:
    def Spalindrome(self, str):
        f=""
        for ch in str:
            if ch.isalnum():
                f+=ch.lower()
        return f==f[::-1]
obj=solution()
print(obj.Spalindrome("ABC 012 ..## 10cBA"))