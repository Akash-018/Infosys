class solution:
    def isArmstrong(self, n): 
        digits = str(n) 
        power = len(digits) 
        total = 0 
 
        for d in digits: 
            total += int(d) ** power 
        return total == n
obj = solution()
print(obj.isArmstrong(153))
            