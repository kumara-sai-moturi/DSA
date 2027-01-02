
class Solution:
    def countSmaller(self, nums):
        n = len(nums)
        counts = [0] * n

        arr = [(nums[i], i) for i in range(n)]

        self.mergesort(arr, counts)

        return counts

    def mergesort(self, arr, counts):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2

        left = self.mergesort(arr[:mid], counts)
        right = self.mergesort(arr[mid:], counts)

        return self.merge(left, right, counts)

    def merge(self, left, right, counts):
        res = []
        i = 0
        j = 0
        smaller = 0

        while i < len(left) and j < len(right):

            if left[i][0] <=  right[j][0]:
                counts[left[i][1]] += smaller

                res.append(left[i])
                i += 1

            else:
                smaller += 1
                res.append(right[j])
                j += 1

        while i < len(left):
            counts[left[i][1]] += smaller
            res.append(left[i])
            i += 1

        while j < len(right):
            res.append(right[j])
            j += 1

        return res
