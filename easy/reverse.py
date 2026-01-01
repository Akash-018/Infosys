class Solution: 
    def reverseString(self, s): 
        result = "" 
        for ch in s: 
            result = ch + result 
        return result 
    
obj = Solution()
print(obj.reverseString("hello"))