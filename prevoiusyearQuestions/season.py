class solution:
    def season(self,n):
        if n==0 or n > 12:
            return "Invalid month"
        if n>=3 and n<=5:
            return "Spring"
        elif n>=6 and n<=8:
            return "Summer"
        elif n>=9 and n<=11:
            return "Autumn"
        else:
            return "Winter"
obj=solution()
print(obj.season(0))