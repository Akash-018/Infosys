class Solution: 
    def getPairs(self, arr): 
        arr.sort() 
        left, right = 0, len(arr) - 1 
        result = [] 
 
        while left < right: 
            s = arr[left] + arr[right] 
            if s == 0: 
                result.append([arr[left], arr[right]]) 
                left += 1 
                right -= 1 
            elif s < 0: 
                left += 1 
            else: 
                right -= 1 
 
        return result
    
obj = Solution()
print(obj.getPairs([-1, 0, 1, 2, -1, -4]))