from collections import Counter

class Solution:
    def longestPalindrome(self, s):
        freq = Counter(s)
        length = 0
        odd_found = False
        
        for count in freq.values():
            length += (count // 2) * 2
            if count % 2 == 1:
                odd_found = True
        
        return length + (1 if odd_found else 0)

# Get input and solve
s = input().strip()
solution = Solution()
result = solution.longestPalindrome(s)
print(result)