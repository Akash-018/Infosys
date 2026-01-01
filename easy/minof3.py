class solution:
    def middle(self,a,b,c):
        return a+b+c - max(a,b,c) - min(a,b,c)
obj=solution()
print(obj.middle(10,5,8))