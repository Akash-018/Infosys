class solution:
    def max_less_than_Y(self,x,y):
        if x<y:
            return x
        for i in range(31,-1,-1):
            if (x>>i)&1:
                candidate =x -(1<<i)
                if candidate<y:
                    return candidate
        return -1
obj=solution()
print(obj.max_less_than_Y(50,10))