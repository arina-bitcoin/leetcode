class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = [[1]]
        for i in range(1, numRows):
            prev_row = res[i - 1]
            res.append([1] + [prev_row[j - 1] + prev_row[j] for j in range(1, i)] + [1])
        return res
