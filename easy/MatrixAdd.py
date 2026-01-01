class solution:
    def Madd(self,A,B):
        n =len(A)
        m =len(A[0])
        result = [[0]*m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                result[i][j] = A[i][j] + B[i][j]
        return result
obj = solution()
A = [[1,2,3]]
B = [[9,8,7]]
print(obj.Madd(A,B))