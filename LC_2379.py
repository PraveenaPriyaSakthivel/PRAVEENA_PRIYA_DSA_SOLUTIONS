class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        W = 0
        sum = 0
        for i in range(k):
            if blocks[i] == "W":
                sum += 1
        min_sum = sum
        for i in range(k,len(blocks)):
            if blocks[i-k] == "W":
                sum -= 1
            if blocks[i] == "W":
                sum +=1
            min_sum = min(sum , min_sum)
        return min_sum
            