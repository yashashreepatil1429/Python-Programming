class Solution:
    def isValid(self, s):
        stack = []

        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for ch in s:
            if ch in "({[":
                stack.append(ch)
            else:
                if ch not in pairs or not stack or stack[-1] != pairs[ch]:
                    return False

                stack.pop()

        return len(stack) == 0


# Main program
obj = Solution()

s = "()[]{}"

result = obj.isValid(s)

print(result)
