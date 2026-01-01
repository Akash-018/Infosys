class solution:
    def Ssort(self, s):
        chars = list(s) 
        chars.sort() 
        return "".join(chars) 
obj = solution()
print(obj.Ssort("bdcae"))