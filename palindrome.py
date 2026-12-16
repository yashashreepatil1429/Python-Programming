class Solution:
    def isPalindrome(self, x):
        original = str(x)
        reverse = ""

        for digit in original:
            reverse = digit + reverse

        if original == reverse:
            return True
        else:
            return False


obj = Solution()
print(obj.isPalindrome(121))
