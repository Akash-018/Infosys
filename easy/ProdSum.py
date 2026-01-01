class Solution: 
    def maxSum(self, A, B): 
        A.sort() 
        B.sort() 
        total = 0 
 
        for i in range(len(B)): 
            total += A[i] * B[i] 
 
        return total
obj = Solution()
A = [1, 4, 2]
B = [5, 4, 4]
print(obj.maxSum(A, B))