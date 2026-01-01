class Solution: 
    def doorStatus(self, n): 
        if int(n**0.5) ** 2 == n: 
            return "open" 
        return "closed" 
    
obj = Solution()
print(obj.doorStatus(4))