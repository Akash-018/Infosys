class Solution:
    def heightOfTree(self, arr):
        if not arr:
            return 0

        def height(index):
            if index >= len(arr) or arr[index] == -1:
                return 0

            left_height = height(2 * index + 1)
            right_height = height(2 * index + 2)

            return 1 + max(left_height, right_height)

        return height(0)


obj = Solution()
print(obj.heightOfTree([1, 2, 3, 4, 5, 7, 5 ,6, 8, 8, 8,8 ,8]))
