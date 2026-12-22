class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = ["a","e","i","o","u"]
        sum = 0
        for i in range(k):
            if s[i] in vowels:
                sum +=1

        max_sum = sum

        for i in range(k,len(s)):
            if s[i-k] in vowels:
                sum -= 1

            if s[i] in vowels:
                sum += 1

            max_sum = max(max_sum, sum)
        return max_sum


